// Builds the report .docx from scratch with docx-js (native Word tables).
// Content: report_content.json beside this script (from extract_content.py). No Markdown is read here.
// Settings: build_config.json beside this script (page size, cover image, page breaks, landscape appendix and body tables).
// Usage: node output/tools/build_docx.js <out.docx>
// If cover_sheet_marker is true, run insert_cover_sheet.py afterwards to place the institution cover sheet.
const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell,
  WidthType, BorderStyle, ShadingType, AlignmentType, HeadingLevel, PageOrientation,
  Footer, PageNumber, TableLayoutType, VerticalAlign, LevelFormat, LineRuleType,
  HorizontalPositionRelativeFrom, VerticalPositionRelativeFrom, TextWrappingType,
} = require('docx');

const ROOT = path.resolve(__dirname, '..', '..');
const OUT = process.argv[2] || path.join(ROOT, 'output', 'report.docx');
const CFG = JSON.parse(fs.readFileSync(path.join(__dirname, 'build_config.json'), 'utf8'));
const { blocks } = JSON.parse(fs.readFileSync(path.join(__dirname, 'report_content.json'), 'utf8'));

// ---------- page geometry (A4, 1-inch margins; DXA) ----------
const A4 = CFG.page_size === 'Letter' ? { width: 12240, height: 15840 } : { width: 11906, height: 16838 };
const MARGIN = 1440;
const PORTRAIT_W = A4.width - 2 * MARGIN;   // 9026
const LANDSCAPE_W = A4.height - 2 * MARGIN; // 13958
const FONT = CFG.font || 'Times New Roman';
const ACCENT = CFG.heading_colour || '2F5496';

// ---------- text helpers ----------
function textRuns(runs, opts = {}) {
  return runs.map(r => new TextRun({
    text: r.t, bold: opts.bold || r.b || undefined, italics: opts.italics || r.i || undefined,
    size: opts.size, font: FONT,
  }));
}
const plain = runs => runs.map(r => r.t).join('');

// ---------- native Word tables ----------
const GREY = '808080';
const edge = { style: BorderStyle.SINGLE, size: 4, color: GREY };
const cellBorders = { top: edge, bottom: edge, left: edge, right: edge };
const tableBorders = { ...cellBorders, insideHorizontal: edge, insideVertical: edge };

function columnPlan(header, rows, totalW) {
  const n = header.length;
  const base = (n <= 4 && rows.length + 1 <= 6) ? 12 : 10;           // 12pt small tables, 10pt larger
  const colSize = [];
  for (let j = 0; j < n; j++) {
    const body = rows.map(r => plain(r[j] || []));
    const avg = body.reduce((a, s) => a + s.length, 0) / Math.max(1, body.length);
    colSize.push(body.some(s => s.includes('http')) || avg > 100 ? 8 : base); // 8pt for URLs / long text
  }
  // widths: each column at least its longest unbreakable word; the rest to the long-text columns
  const segs = s => s.split(/[\s/\-]+/).filter(Boolean);
  const PAD = 170, mins = [], weights = [];
  for (let j = 0; j < n; j++) {
    const head = Math.max(1, ...segs(plain(header[j])).map(x => x.length)) * base * 12;
    const bodyW = Math.max(1, ...rows.flatMap(r => segs(plain(r[j] || [])).map(x => x.length))) * colSize[j] * 10.5;
    mins.push(Math.max(head, bodyW) + PAD);
    const all = [header, ...rows].map(r => plain(r[j] || []).length);
    weights.push(Math.sqrt((all.reduce((a, b) => a + b, 0) / all.length) * colSize[j]));
  }
  const sumMin = mins.reduce((a, b) => a + b, 0), sumW = weights.reduce((a, b) => a + b, 0);
  let widths = sumMin >= totalW
    ? mins.map(m => Math.floor(totalW * m / sumMin))
    : mins.map((m, j) => Math.floor(m + (totalW - sumMin) * weights[j] / sumW));
  widths[n - 1] += totalW - widths.reduce((a, b) => a + b, 0);
  return { base, colSize, widths };
}

function buildTable(header, rows, totalW) {
  const { base, colSize, widths } = columnPlan(header, rows, totalW);
  const keep = rows.length + 1 <= 8;
  const cell = (runs, j, isHead) => new TableCell({
    width: { size: widths[j], type: WidthType.DXA },
    borders: cellBorders,
    shading: isHead ? { type: ShadingType.CLEAR, color: 'auto', fill: 'D9D9D9' } : undefined,
    margins: { top: 29, bottom: 29, left: 72, right: 72 },
    verticalAlign: VerticalAlign.TOP,
    children: [new Paragraph({
      style: 'TableText', keepNext: keep,
      children: textRuns(runs, { bold: isHead, size: 2 * (isHead ? base : colSize[j]) }),
    })],
  });
  return new Table({
    width: { size: totalW, type: WidthType.DXA },
    columnWidths: widths,
    layout: TableLayoutType.FIXED,
    alignment: AlignmentType.CENTER,
    borders: tableBorders,
    rows: [
      new TableRow({ tableHeader: true, cantSplit: true, children: header.map((c, j) => cell(c, j, true)) }),
      ...rows.map(r => new TableRow({
        cantSplit: true,
        children: header.map((_, j) => cell(r[j] || [{ t: '' }], j, false)),
      })),
    ],
  });
}

// ---------- figures ----------
function pngSize(file) {
  const b = fs.readFileSync(file);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}
function figure(blk) {
  const file = path.join(ROOT, blk.path);
  const { w, h } = pngSize(file);
  const widthPx = 6.25 * 96;
  return [
    new Paragraph({
      alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 120, after: 60 },
      children: [new ImageRun({ type: 'png', data: fs.readFileSync(file), transformation: { width: widthPx, height: Math.round(widthPx * h / w) } })],
    }),
    new Paragraph({ style: 'FigureCaption', children: textRuns(blk.caption) }),
  ];
}

// ---------- body blocks to Word elements ----------
const NEW_PAGE_HEADS = new Set(CFG.new_page_headings || ['Introduction', 'References']);
const NEW_PAGE_PREFIX = CFG.new_page_prefix || 'Appendix';
const LAND = CFG.landscape_from_heading || null;
function render(list, width) {
  const out = [];
  let inRefs = false, prev = null;
  for (const blk of list) {
    if (blk.type === 'h1') {
      inRefs = blk.text === 'References';
      const newPage = NEW_PAGE_HEADS.has(blk.text) || (blk.text.startsWith(NEW_PAGE_PREFIX) && !(LAND && blk.text.startsWith(LAND)));
      out.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: newPage, children: [new TextRun({ text: blk.text })] }));
    } else if (blk.type === 'h2') {
      out.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun({ text: blk.text })] }));
    } else if (blk.type === 'p') {
      const sole = blk.runs.length === 1 && blk.runs[0].b;
      const afterTable = prev && prev.type === 'table';
      out.push(new Paragraph({ style: inRefs ? 'ReferenceEntry' : 'Body', keepNext: sole,
        spacing: afterTable ? { before: 200 } : undefined, children: textRuns(blk.runs) }));
    } else if (blk.type === 'caption') {
      out.push(new Paragraph({ style: 'TableCaption', children: [new TextRun({ text: blk.text })] }));
    } else if (blk.type === 'table') {
      out.push(buildTable(blk.header, blk.rows, width));
    } else if (blk.type === 'note') {
      out.push(new Paragraph({ style: 'TableNote', children: textRuns(blk.runs) }));
    } else if (blk.type === 'figure') {
      out.push(...figure(blk));
    }
    prev = blk;
  }
  return out;
}

// split the content into portrait and landscape segments: the Appendix A heading to its first note
// (landscape_from_heading), and each body table named in landscape_tables, from its caption to its note
const landRanges = [];
const iA = LAND ? blocks.findIndex(b => b.type === 'h1' && b.text.startsWith(LAND)) : -1;
if (iA >= 0) landRanges.push([iA, blocks.findIndex((b, k) => k > iA && b.type === 'note')]);
for (const lab of (CFG.landscape_tables || [])) {
  const c = blocks.findIndex(b => b.type === 'caption' && b.text.startsWith(lab + ' '));
  if (c < 0) { console.warn('landscape table not found:', lab); continue; }
  const t = blocks.findIndex((b, k) => k > c && b.type === 'table');
  let e = t; while (e + 1 < blocks.length && blocks[e + 1].type === 'note') e++;
  landRanges.push([c, e]);
}
landRanges.sort((a, b) => a[0] - b[0]);
const segments = []; let pos = 0;
for (const [a, b] of landRanges) {
  if (a > pos) segments.push({ land: false, list: blocks.slice(pos, a) });
  segments.push({ land: true, list: blocks.slice(a, b + 1) });
  pos = b + 1;
}
if (pos < blocks.length) segments.push({ land: false, list: blocks.slice(pos) });

// ---------- styles ----------
const styles = {
  default: { document: { run: { font: FONT, size: 24 } } },
  paragraphStyles: [
    { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Body', quickFormat: true,
      run: { font: FONT, size: 40, bold: true, color: ACCENT },
      paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, keepLines: true, outlineLevel: 0 } },
    { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Body', quickFormat: true,
      run: { font: FONT, size: 28, bold: true, color: ACCENT },
      paragraph: { spacing: { before: 200, after: 100 }, keepNext: true, keepLines: true, outlineLevel: 1 } },
    { id: 'Body', name: 'Report Body', basedOn: 'Normal', quickFormat: true,
      run: { font: FONT, size: 24 },
      paragraph: { alignment: AlignmentType.JUSTIFIED, spacing: { before: 0, after: 160, line: 276 } } },
    { id: 'ReferenceEntry', name: 'Reference Entry', basedOn: 'Body',
      run: { font: FONT, size: 24 },
      paragraph: { alignment: AlignmentType.LEFT, spacing: { before: 0, after: 160, line: 276 } } },
    { id: 'TableCaption', name: 'Table Caption', basedOn: 'Normal',
      run: { font: FONT, size: 22, bold: true },
      paragraph: { spacing: { before: 200, after: 80 }, keepNext: true, keepLines: true } },
    { id: 'FigureCaption', name: 'Figure Caption', basedOn: 'Normal',
      run: { font: FONT, size: 22 },
      paragraph: { alignment: AlignmentType.CENTER, spacing: { before: 0, after: 240 } } },
    { id: 'TableText', name: 'Table Text', basedOn: 'Normal',
      run: { font: FONT, size: 20 },
      paragraph: { alignment: AlignmentType.LEFT, spacing: { before: 0, after: 0, line: 240 } } },
    { id: 'TableNote', name: 'Table Note', basedOn: 'Normal',
      run: { font: FONT, size: 20, italics: true },
      paragraph: { alignment: AlignmentType.JUSTIFIED, spacing: { before: 60, after: 240, line: 240 } } },
  ],
};

const footer = new Footer({
  children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 22 })] })],
});
const portrait = { page: { size: { width: A4.width, height: A4.height, orientation: PageOrientation.PORTRAIT }, margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN } } };
const landscape = { page: { size: { width: A4.width, height: A4.height, orientation: PageOrientation.LANDSCAPE }, margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN } } };

// cover image (optional): full page, zero margins
const cover = CFG.cover_image ? path.join(ROOT, CFG.cover_image) : null;
const cs = cover ? pngSize(cover) : null;
// the image is floated behind the text at the page's top-left corner and sized to the whole page,
// so it fills the paper edge to edge without pushing an empty second page
const coverH = Math.round(A4.height / 1440 * 96);
const coverW = Math.round(A4.width / 1440 * 96);

const doc = new Document({
  creator: CFG.author || '',
  title: CFG.title || '',
  styles,
  // one list definition so that numbering.xml exists for a cover sheet with numbered lists
  numbering: { config: [{ reference: 'unused', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT }] }] },
  sections: [
    ...(cover ? [{ properties: { page: { size: { width: A4.width, height: A4.height }, margin: { top: 0, bottom: 0, left: 0, right: 0, header: 0, footer: 0 } } },
      children: [new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 0, after: 0, line: 240, lineRule: LineRuleType.AUTO },
        children: [new ImageRun({ type: 'png', data: fs.readFileSync(cover), transformation: { width: coverW, height: coverH },
          floating: { horizontalPosition: { relative: HorizontalPositionRelativeFrom.PAGE, offset: 0 },
            verticalPosition: { relative: VerticalPositionRelativeFrom.PAGE, offset: 0 },
            behindDocument: true, allowOverlap: true, wrap: { type: TextWrappingType.NONE } } })] })] }] : []),
    // front pages: assignment cover page and peer review form (from cover_fields.json), then the page
    // reserved for the table of contents (inserted in Word with References > Table of Contents); no page numbers
    ...(CFG.cover_fields || CFG.blank_toc_page ? [{ properties: portrait,
      children: [
        ...(CFG.cover_fields ? require('./front_pages.js')({ fields: JSON.parse(fs.readFileSync(path.join(ROOT, CFG.cover_fields), 'utf8')), FONT, ACCENT, WIDTH: PORTRAIT_W }) : []),
        ...(CFG.blank_toc_page ? [new Paragraph({ pageBreakBefore: !!CFG.cover_fields, children: [] })] : []),
      ] }] : []),
    ...segments.map((seg, k) => ({
      properties: k === 0 ? { ...portrait, page: { ...portrait.page, pageNumbers: { start: 1 } } } : (seg.land ? landscape : portrait),
      footers: { default: footer },
      children: [
        ...(k === 0 && CFG.cover_sheet_marker ? [new Paragraph({ children: [new TextRun('@@COVER_SHEET@@')] })] : []),
        ...render(seg.list, seg.land ? LANDSCAPE_W : PORTRAIT_W),
      ] })),
  ],
});

Packer.toBuffer(doc).then(buf => { fs.writeFileSync(OUT, buf); console.log('saved', OUT); });
