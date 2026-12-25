---
name: arabic-worksheets
description: Generate a printable A4 Arabic worksheet or quiz for a primary grade (maths, Arabic, science), right to left, with a separate answer sheet. Use when someone asks for ورقة عمل, امتحان, تدريب, or a printable worksheet for a child in ابتدائي.
---

# Arabic worksheets

Two tools on the `worksheets` MCP server: `list_scope`, `generate_worksheet`.

## The printed file is the product

The value here is a page that prints correctly, not a wall of text. So:

- Always generate `format: "both"` unless the person asks otherwise: a DOCX built with real `<w:bidi/>` paragraph and `<w:rtl/>` run properties (python-docx cannot do this), and an A4 print-ready HTML file with `dir="rtl"`.
- The answer sheet is a **separate file** (`-answers.docx`, `-answers.html`). Never print answers on the student page.
- Say which file is which when you hand them over.

## Scope, not free text

`list_scope` returns the fixed table that ships with the plugin: subject, grade, topic id, Arabic topic name. Pick a topic from that table; a topic id that is not in it returns `UNKNOWN_TOPIC` with the valid list.

The table is written in the repo. It is **not** an official Ministry of Education document, and say so if anyone asks whether it follows the ministry's curriculum.

## Determinism

Same `subject`, `grade`, `topic`, `count` and `seed` gives the same sheet. Change the seed for a second version of the same topic.

## Answers

Maths answers are computed by the generator, not typed. Arabic and science items come from a fixed bank, each item carrying its own answer. The answer sheet is built from the same data, so it cannot drift from the questions.

## What it does not do

- No free-form question writing and no topic outside the table.
- No images, no PDF export (DOCX and HTML print straight from Word or a browser), no automatic marking of a filled sheet.
- No claim to match a specific school's syllabus.
