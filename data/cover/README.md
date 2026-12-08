# Cover material for the Word build

| File | What it is |
|---|---|
| `cover_image.png` | Designed cover (Han01_Team5), A4 ratio at 200 dpi; the build floats it behind the text so it fills the first page edge to edge |
| `cover_fields.json` | Values for the assignment cover page and the peer review form. Text in [square brackets] is a placeholder, highlighted yellow when built |
| `cover_sheet.docx` | Generated: the brief's own cover page and peer review form (example table dropped), filled from `cover_fields.json`. Do not edit by hand; edit the JSON and regenerate |

## Page order in the built report
1. Cover image (full page, no margins)
2. Assignment cover page (from the brief)
3. Peer review form (from the brief; four members, 100% each)
4. Blank page for Word's table of contents (References > Table of Contents; Heading 1 and Heading 2 are picked up)
5. Report from the Executive Summary on

## Build
```bash
python3 output/tools/make_cover_sheet.py
python3 output/tools/extract_content.py draft/<file>.md --start "Executive Summary"
node output/tools/build_docx.js output/<report>.docx
python3 output/tools/insert_cover_sheet.py output/<report>.docx data/cover/cover_sheet.docx
```
