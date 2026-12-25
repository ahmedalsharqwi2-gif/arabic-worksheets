"""Minimal DOCX writer with real right-to-left paragraphs.

python-docx is not used: it does not expose <w:bidi/> or <w:rtl/>. A DOCX is a
zip of XML parts, so the two tags are written directly. Page is A4 with the
margins a printed worksheet needs.
"""
import zipfile
from xml.sax.saxutils import escape

CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>"""

RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

STYLES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:docDefaults><w:rPrDefault><w:rPr>
<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/>
<w:sz w:val="28"/><w:szCs w:val="28"/><w:rtl/>
</w:rPr></w:rPrDefault></w:docDefaults>
</w:styles>"""


def _p(text, bold=False, size=None, space_after=120, center=False):
    rpr = "<w:rPr><w:rtl/>" + ("<w:b/>" if bold else "")
    if size:
        rpr += f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>'
    rpr += "</w:rPr>"
    jc = '<w:jc w:val="center"/>' if center else ""
    ppr = f'<w:pPr><w:bidi/>{jc}<w:spacing w:after="{space_after}"/></w:pPr>'
    return f"<w:p>{ppr}<w:r>{rpr}<w:t xml:space=\"preserve\">{escape(text)}</w:t></w:r></w:p>"


def _hr():
    return ('<w:p><w:pPr><w:bidi/><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="1" w:color="999999"/></w:pBdr>'
            '<w:spacing w:after="200"/></w:pPr></w:p>')


def write_docx(path, title, subtitle, sections):
    """sections: list of (heading, [lines])"""
    body = [_p(title, bold=True, size=40, center=True, space_after=60),
            _p(subtitle, size=24, center=True, space_after=240)]
    for heading, lines in sections:
        body.append(_p(heading, bold=True, size=32, space_after=120))
        for line in lines:
            body.append(_p(line, size=28, space_after=140))
        body.append(_hr())
    sect = ('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="708" w:footer="708" w:gutter="0"/>'
            '<w:bidi/></w:sectPr>')
    doc = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
           '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
           f'<w:body>{"".join(body)}{sect}</w:body></w:document>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/styles.xml", STYLES)
        z.writestr("word/document.xml", doc)
    return path
