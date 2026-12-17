// Assignment cover page and peer review form, built natively from data/cover/cover_fields.json.
// The content follows the brief's templates; the layout is the report's own (font, accent colour, tables).
// Text in [square brackets] is a placeholder and is highlighted yellow.
const {
  Paragraph, TextRun, Table, TableRow, TableCell, WidthType, BorderStyle, ShadingType,
  AlignmentType, VerticalAlign, TableLayoutType,
} = require('docx');

module.exports = function frontPages({ fields, FONT, ACCENT, WIDTH }) {
  const LINE = 'BFC9DA', TINT = 'E9EEF6';
  const border = { style: BorderStyle.SINGLE, size: 4, color: LINE };
  const borders = { top: border, bottom: border, left: border, right: border, insideHorizontal: border, insideVertical: border };

  const runs = (text, o = {}) => String(text).split(/(\[[^\]]*\])/).filter(Boolean).map(piece =>
    new TextRun({ text: piece, font: FONT, size: o.size || 22, bold: o.bold, color: o.color,
      highlight: piece.startsWith('[') ? 'yellow' : undefined }));
  const para = (text, o = {}) => new Paragraph({ alignment: o.align || AlignmentType.LEFT,
    spacing: { before: o.before || 0, after: o.after ?? 0, line: 264 }, keepNext: o.keepNext, children: runs(text, o) });
  const cell = (content, w, o = {}) => new TableCell({
    width: { size: w, type: WidthType.DXA }, verticalAlign: o.valign || VerticalAlign.CENTER,
    shading: o.fill ? { type: ShadingType.CLEAR, color: 'auto', fill: o.fill } : undefined,
    margins: { top: 90, bottom: 90, left: 120, right: 120 },
    children: (Array.isArray(content) ? content : [content]).map(t => para(t, o)) });
  const title = (text, o = {}) => [
    new Paragraph({ pageBreakBefore: !!o.pageBreak, spacing: { before: 0, after: 60 },
      children: [new TextRun({ text, font: FONT, size: 36, bold: true, color: ACCENT })] }),
    new Paragraph({ spacing: { before: 0, after: 240 }, border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: ACCENT, space: 4 } }, children: [] }),
  ];

  // ---------- assignment cover page ----------
  const C = fields.cover;
  const rows = [
    ['Subject code', C['Subject Code']],
    ['Subject name', C['Subject Name'] || 'Financial Markets and Institutions'],
    ['Location and campus', C['Location & Campus']],
    ['Title of assignment', C['Title of Assignment']],
    ['Team name', C['Team name']],
    ['Team members (names and student IDs)', C['Team members']],
    ["Teacher's name", C['Teachers Name']],
    ['Assignment due date', C['Assignment due date']],
    ['Date of submission', C['Date of Submission']],
    ['Number of pages (including the cover image and this page)', C['Number of pages']],
    ['Word count', C['Word Count']],
    ['AI use statement', C['AI use statement']],
  ];
  const LW = Math.round(WIDTH * 0.34), RW = WIDTH - LW;
  const coverTable = new Table({ width: { size: WIDTH, type: WidthType.DXA }, columnWidths: [LW, RW], layout: TableLayoutType.FIXED, borders,
    rows: rows.map(([k, v]) => new TableRow({ cantSplit: true, children: [
      cell(k, LW, { bold: true, fill: TINT, color: '1F2A44', valign: VerticalAlign.TOP }),
      cell(v, RW, { valign: VerticalAlign.TOP })] })) });
  const coverPage = [
    ...title('Assignment Cover Page'),
    para('RMIT University Vietnam', { color: '595959', after: 200 }),
    coverTable,
  ];

  // ---------- peer review form ----------
  const P = fields.peer_review, names = P.members, pct = P.contribution;
  const intro = [
    'Each team member gives a mark out of 100 to every teammate for their participation in this project. Members respect their teammates’ decisions and do not pressure anyone during the peer review. Every member signs this form to show agreement with the contribution marks.',
    'The final individual mark for this assessment is adjusted by the peer evaluation: a member with a contribution of 80% receives 80% of the team’s mark.',
  ];
  const n = names.length, FW = Math.round(WIDTH * 0.24), CW = Math.floor((WIDTH - FW) / n);
  const head = new TableRow({ tableHeader: true, children: [
    cell('Marks given by', FW, { bold: true, fill: ACCENT, color: 'FFFFFF' }),
    ...names.map(m => cell(['Mark given to', m], CW, { bold: true, fill: ACCENT, color: 'FFFFFF', align: AlignmentType.CENTER })) ] });
  const body = names.map((giver, i) => new TableRow({ children: [
    cell(giver, FW, { bold: true, fill: TINT, color: '1F2A44' }),
    ...names.map((_, j) => cell(i === j ? `${pct} (self)` : String(pct), CW, { align: AlignmentType.CENTER })) ] }));
  const avg = new TableRow({ children: [
    cell('Average contribution', FW, { bold: true, fill: TINT, color: '1F2A44' }),
    ...names.map(() => cell(`${pct}%`, CW, { bold: true, align: AlignmentType.CENTER })) ] });
  const sign = new TableRow({ height: { value: 900, rule: 'atLeast' }, children: [
    cell('Signature', FW, { bold: true, fill: TINT, color: '1F2A44' }),
    ...names.map((_, j) => cell((P.signatures || [])[j] || '', CW, { align: AlignmentType.CENTER })) ] });
  const peerTable = new Table({ width: { size: FW + CW * n, type: WidthType.DXA }, columnWidths: [FW, ...names.map(() => CW)],
    layout: TableLayoutType.FIXED, borders, rows: [head, ...body, avg, sign] });

  const partsHead = para('Parts of the report and trading completed by each member', { bold: true, color: ACCENT, size: 24, before: 120, after: 120, keepNext: true });
  const partsTable = new Table({ width: { size: WIDTH, type: WidthType.DXA }, columnWidths: [FW, WIDTH - FW], layout: TableLayoutType.FIXED, borders,
    rows: P.parts.map(line => {
      const k = line.indexOf(':');
      return new TableRow({ cantSplit: true, children: [
        cell(line.slice(0, k), FW, { bold: true, fill: TINT, color: '1F2A44' }),
        cell(line.slice(k + 1).trim(), WIDTH - FW)] });
    }) });

  const peerPage = [
    ...title('Peer Review Form', { pageBreak: true }),
    ...intro.map(t => para(t, { after: 160 })),
    partsHead, partsTable,
    para('Contribution marks', { bold: true, color: ACCENT, size: 24, before: 280, after: 120, keepNext: true }),
    peerTable,
  ];
  return [...coverPage, ...peerPage];
};
