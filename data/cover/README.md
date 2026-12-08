# Cover material for the Word build

| File | What it is |
|---|---|
| `cover_image.png` | Designed cover (Han01_Team5), A4 ratio at 200 dpi; the build floats it behind the text so it fills the first page edge to edge |
| `cover_fields.json` | Content of the assignment cover page and the peer review form (fields from the brief's templates). Text in [square brackets] is a placeholder, highlighted yellow when built. The layout is the report's own, set in `output/tools/front_pages.js` (author, 8 Dec: content only, not a replica of the brief's pages) |

## Page order in the built report
1. Cover image (full page, no margins)
2. Assignment cover page (the brief's fields)
3. Peer review form (the brief's content: instructions, parts completed by each member, contribution marks of 100% each, signatures)
4. Blank page for Word's table of contents (References > Table of Contents; Heading 1 and Heading 2 are picked up)
5. Glossary, then Abbreviations (each on a new page; page numbers start at 1 here, the front pages carry none)
6. Report from the Executive Summary on

## Build
```bash
python3 output/tools/extract_content.py draft/<file>.md --start "Glossary"
node output/tools/build_docx.js output/<report>.docx
```
