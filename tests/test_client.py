#!/usr/bin/env python3
"""Speak MCP to the server and generate a grade 4 and a grade 6 worksheet."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERVER = os.path.join(ROOT, "server", "worksheets_mcp.py")
OUT = "/workspace/plugins/arabic-worksheets/tests/out"
os.makedirs(OUT, exist_ok=True)
os.environ["WORKSHEETS_OUT"] = OUT

calls = [
    ("list_scope", {}),
    ("generate_worksheet", {"subject": "math", "grade": 4, "topic": "fractions", "count": 6, "seed": 42, "format": "both"}),
    ("generate_worksheet", {"subject": "arabic", "grade": 6, "topic": "sentence", "count": 5, "seed": 7, "format": "both"}),
    ("generate_worksheet", {"subject": "science", "grade": 6, "topic": "cell", "count": 4, "seed": 3, "format": "docx"}),
]
env = dict(os.environ)
proc = subprocess.Popen([sys.executable, SERVER], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, env=env)
payloads = [{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}]
for i, (n, a) in enumerate(calls, 10):
    payloads.append({"jsonrpc": "2.0", "id": i, "method": "tools/call", "params": {"name": n, "arguments": a}})
for p in payloads:
    proc.stdin.write(json.dumps(p) + "\n")
proc.stdin.close()
out = [json.loads(l) for l in proc.stdout if l.strip()]
proc.wait()
print("server:", out[0]["result"]["serverInfo"])
print("tools:", [t["name"] for t in out[1]["result"]["tools"]])
for resp in out[2:]:
    d = json.loads(resp["result"]["content"][0]["text"])
    if not d.get("ok"):
        print("FAILED:", d); continue
    if "scope" in d:
        print("\nscope: subjects", list(d["scope"]), "grades", d["grades"])
        continue
    print(f"\n{d['subject']} grade {d['grade']} / {d['topic_ar']} / {d['count']} questions / seed {d['seed']}")
    for f, p in d["files"].items():
        print(f"   {f}: {p} ({os.path.getsize(p)} bytes)")
    print("   first Q:", d["questions"][0]["q"], "| A:", d["questions"][0]["a"])
