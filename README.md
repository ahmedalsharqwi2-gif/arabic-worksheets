# Arabic Worksheets

A printable A4 Arabic worksheet for a primary grade, right to left, with a separate answer sheet. Maths, Arabic and science, grades 1-6. Local MCP server, Python 3 standard library only.

## Why the formatting is the work

Right-to-left in DOCX is not a font setting. It needs `<w:bidi/>` on the paragraph and `<w:rtl/>` on the run, and `python-docx` exposes neither. This plugin writes the DOCX package itself (zip of XML parts), so every paragraph carries real bidi properties and the section is A4 with print margins. It also emits a print-ready HTML file with `@page { size: A4 }`, `dir="rtl"` and a serif Arabic font stack, for printing straight from a browser.

## What you get

- `*.docx` — the worksheet, A4, RTL, numbered questions.
- `*-answers.docx` — the answer sheet, a separate file.
- `*.html` / `*-answers.html` — the same, print-ready.

## Scope table

`list_scope` returns the fixed table: for each subject and grade, the named topics. Examples: grade 4 maths covers multiplication, division with remainder, comparing fractions, perimeter and area; grade 6 Arabic covers كان وأخواتها, المفعول به, جمع التكسير, الألف اللينة; grade 6 science covers الخلية, القوى والحركة, التوصيل الحراري.

The table ships with the plugin. It is **not** an official Ministry of Education document and makes no claim to match a specific school's syllabus.

## Answers are not written by hand

Maths answers are computed by the generator (`a × b`, `a ÷ b` with remainder, fraction comparison signs, areas). Arabic and science items come from a fixed bank where each item carries its own answer. The answer sheet is generated from the same data as the questions.

Deterministic: the same `subject, grade, topic, count, seed` gives the same sheet.

## Install

```json
{"mcpServers": {"worksheets": {"type": "stdio", "command": "python3", "args": ["<repo>/server/worksheets_mcp.py"]}}}
```

## Test

```bash
python3 tests/test_client.py
```

Generates three real worksheets: maths grade 4 (comparing fractions, 6 questions, seed 42), Arabic grade 6 (كان وأخواتها, 5 questions, seed 7) and science grade 6 (الخلية, 4 questions, seed 3), each with a separate answer sheet, DOCX and HTML.

The DOCX was then converted to PDF with LibreOffice and rendered to an image to check it visually: the title and questions render right to left, the numbers are on the right, the fractions sit in parentheses in the right order, and the page is A4. That render is what the "it prints correctly" claim rests on, not the XML alone.

## What it does not do

- No free-form question writing: topics come from the table.
- No PDF export (DOCX and HTML print from Word or a browser) and no automatic marking of a filled sheet.
- No images or illustrations.

## Licence

MIT. Needs `python3`; printing needs Word or a browser.
