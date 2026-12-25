#!/usr/bin/env python3
"""MCP server (JSON-RPC 2.0 over stdio) for arabic-worksheets.

Tools:
  list_scope          - the fixed scope table: which subjects, grades and topics exist.
  generate_worksheet  - build a printable A4 worksheet (DOCX and/or HTML) plus a separate
                        answer sheet, from the fixed scope table and the generators.

Answers are computed for maths and stored with each item for Arabic and science,
so the answer sheet is never written by hand.
"""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from curriculum import SCOPE, SUBJECTS_AR, GRADES  # noqa: E402
from generators import generate  # noqa: E402
from docx_rtl import write_docx  # noqa: E402
from html_print import write_html  # noqa: E402

SERVER_INFO = {"name": "arabic-worksheets", "version": "1.0.0"}
OUT_DIR = os.environ.get("WORKSHEETS_OUT") or os.path.join(tempfile.gettempdir(), "arabic-worksheets")

TOOLS = [
    {"name": "list_scope",
     "description": ("List the fixed scope table: subjects, grades and the named topics each grade covers. "
                     "The table ships with the plugin; it is not an official Ministry of Education document."),
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "generate_worksheet",
     "description": ("Generate a printable Arabic worksheet for a primary grade: A4, right-to-left, with a "
                     "separate answer sheet. Output is a DOCX built with real <w:bidi/>/<w:rtl/> paragraph and "
                     "run properties, and/or a print-ready A4 HTML file. Content comes from the fixed scope "
                     "table and deterministic generators, seeded so the same seed gives the same sheet."),
     "inputSchema": {"type": "object", "properties": {
         "subject": {"type": "string", "enum": ["math", "arabic", "science"]},
         "grade": {"type": "integer", "description": "Primary grade, 1-6."},
         "topic": {"type": "string", "description": "A topic id from list_scope for that subject and grade."},
         "count": {"type": "integer", "description": "Questions per topic, 3-20. Default 8."},
         "seed": {"type": "integer", "description": "Deterministic seed. Default 1."},
         "format": {"type": "string", "enum": ["docx", "html", "both"], "description": "Default docx."},
         "title": {"type": "string", "description": "Optional title line."}},
         "required": ["subject", "grade", "topic"]}},
]

HANDLERS = {}


def list_scope(args):
    out = {}
    for (subject, grade), topics in sorted(SCOPE.items()):
        out.setdefault(subject, {}).setdefault(str(grade), [])
        out[subject][str(grade)] = [{"topic": t, "name_ar": name} for t, name in topics]
    return {"ok": True, "subjects": {k: SUBJECTS_AR[k] for k in out},
            "grades": GRADES, "scope": out,
            "note_ar": "الجدول ده مكتوب في الإضافة نفسها، مش وثيقة رسمية من وزارة التربية والتعليم.",
            "note_en": "This table ships with the plugin. It is not an official Ministry of Education document."}


def generate_worksheet(args):
    subject = (args.get("subject") or "").lower()
    try:
        grade = int(args.get("grade"))
    except (TypeError, ValueError):
        return {"ok": False, "error": "BAD_GRADE"}
    topic = (args.get("topic") or "").strip()
    count = max(3, min(int(args.get("count") or 8), 20))
    seed = int(args.get("seed") or 1)
    fmt = (args.get("format") or "docx").lower()
    key = (subject, grade)
    if key not in SCOPE:
        return {"ok": False, "error": "NO_SCOPE_FOR_GRADE",
                "message_en": "No scope for this subject and grade. Call list_scope.",
                "message_ar": "مفيش منهج مسجّل للمادة والصف دول. نادِ list_scope."}
    valid = [t for t, _ in SCOPE[key]]
    if topic not in valid:
        return {"ok": False, "error": "UNKNOWN_TOPIC", "valid_topics": valid}
    items = generate(subject, grade, topic, count, seed)
    if not items:
        return {"ok": False, "error": "EMPTY_GENERATION"}
    topic_ar = dict(SCOPE[key])[topic]
    title = args.get("title") or f"ورقة عمل — {SUBJECTS_AR[subject]} — الصف {grade}"
    subtitle = f"{topic_ar} · {len(items)} سؤالًا · ورقة إجابات منفصلة"
    numbered = [f"{i+1}. {it['q']}" for i, it in enumerate(items)]
    sections = [(topic_ar, numbered)]
    answers = [("الإجابات", [f"{i+1}. {it['a']}" for i, it in enumerate(items)])]

    os.makedirs(OUT_DIR, exist_ok=True)
    base = f"{subject}-g{grade}-{topic}-s{seed}"
    paths = {}
    if fmt in ("docx", "both"):
        paths["worksheet_docx"] = write_docx(os.path.join(OUT_DIR, base + ".docx"), title, subtitle, sections)
        paths["answers_docx"] = write_docx(os.path.join(OUT_DIR, base + "-answers.docx"),
                                           "ورقة الإجابات", f"{title} — {topic_ar}", answers)
    if fmt in ("html", "both"):
        paths["worksheet_html"] = write_html(os.path.join(OUT_DIR, base + ".html"), title, subtitle, sections)
        paths["answers_html"] = write_html(os.path.join(OUT_DIR, base + "-answers.html"),
                                           "ورقة الإجابات", f"{title} — {topic_ar}", answers)
    return {"ok": True, "subject": subject, "grade": grade, "topic": topic, "topic_ar": topic_ar,
            "count": len(items), "seed": seed, "format": fmt, "files": paths,
            "questions": items,
            "note_ar": "الورقة A4 باتجاه من اليمين لليسار. ورقة الإجابات ملف منفصل.",
            "note_en": "A4, right-to-left. The answer sheet is a separate file."}


HANDLERS["list_scope"] = list_scope
HANDLERS["generate_worksheet"] = generate_worksheet


def handle(req):
    method, rid = req.get("method"), req.get("id")
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": rid, "result": {"protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}}, "serverInfo": SERVER_INFO}}
    if method in ("notifications/initialized", "initialized"):
        return None
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        p = req.get("params") or {}
        fn = HANDLERS.get(p.get("name"))
        if not fn:
            return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32602, "message": f"Unknown tool: {p.get('name')}"}}
        try:
            out = fn(p.get("arguments") or {})
        except ValueError as e:
            out = {"ok": False, "error": str(e)}
        return {"jsonrpc": "2.0", "id": rid, "result": {
            "content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False, indent=2)}], "isError": False}}
    if method == "ping":
        return {"jsonrpc": "2.0", "id": rid, "result": {}}
    return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}) + "\n")
            sys.stdout.flush()
            continue
        resp = handle(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
