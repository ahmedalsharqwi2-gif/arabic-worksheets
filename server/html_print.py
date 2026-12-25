"""A4 print-ready HTML, right to left, with a serif Arabic stack."""
TEMPLATE = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>
  @page {{ size: A4; margin: 18mm 16mm; }}
  html, body {{ margin: 0; padding: 0; }}
  body {{ font-family: "Amiri", "Scheherazade New", "Traditional Arabic", "Times New Roman", serif;
         direction: rtl; text-align: right; color: #111; font-size: 15pt; line-height: 2; }}
  h1 {{ font-size: 22pt; text-align: center; margin: 0 0 4mm; }}
  .meta {{ text-align: center; font-size: 11pt; color: #444; margin-bottom: 6mm; }}
  .name {{ display: flex; gap: 8mm; font-size: 12pt; margin-bottom: 6mm; border-bottom: 1px solid #999; padding-bottom: 3mm; }}
  h2 {{ font-size: 15pt; margin: 6mm 0 2mm; border-bottom: 1px solid #bbb; padding-bottom: 1mm; }}
  ol {{ padding-right: 8mm; margin: 0; }}
  li {{ margin-bottom: 3mm; page-break-inside: avoid; }}
  .answers li {{ color: #0a5; }}
  @media print {{ .no-print {{ display: none; }} }}
</style>
</head>
<body>
<h1>{title}</h1>
<div class="meta">{subtitle}</div>
<div class="name"><span>الاسم: ................................</span><span>الصف: ..............</span><span>التاريخ: ............</span></div>
{body}
</body>
</html>
"""


def _ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def write_html(path, title, subtitle, sections):
    parts = []
    for heading, lines in sections:
        parts.append(f"<h2>{heading}</h2>")
        parts.append(_ol(lines))
    html = TEMPLATE.format(title=title, subtitle=subtitle, body="\n".join(parts))
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path
