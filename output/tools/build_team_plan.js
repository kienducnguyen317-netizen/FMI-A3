const fs = require("fs");
const { EVENTS, EVENT_ASK } = require("./events.js");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  AlignmentType, LevelFormat, HeadingLevel, BorderStyle, Footer, PageNumber, TableLayoutType, ImageRun,
} = require("docx");

const W = 9638; // content width in DXA (A4, 1134 margins)
const FONT = "Arial";
const NAVY = "1F3864";
const GREY = "BFBFBF";
const HEAD_FILL = "DCE6F2";
const NOTE_FILL = "FFF2CC";

// ---------- helpers ----------
function runs(text, base = {}) {
  // **bold** and `code` markup
  const out = [];
  const parts = text.split(/(\*\*[^*]+\*\*|`[^`]+`)/g).filter((s) => s !== "");
  for (const part of parts) {
    if (part.startsWith("**")) out.push(new TextRun({ text: part.slice(2, -2), bold: true, font: FONT, ...base }));
    else if (part.startsWith("`")) out.push(new TextRun({ text: part.slice(1, -1), font: "Consolas", ...base, size: (base.size || 21) - 2 }));
    else out.push(new TextRun({ text: part, font: FONT, ...base }));
  }
  return out;
}
function p(text, opts = {}) {
  return new Paragraph({
    spacing: { before: opts.before ?? 0, after: opts.after ?? 100, line: 276 },
    alignment: opts.align,
    keepNext: opts.keepNext,
    children: runs(text, opts.run || {}),
  });
}
function h1(text) { return new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text, font: FONT })] }); }
function h2(text) { return new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun({ text, font: FONT })] }); }
function bullets(items, ref = "bullets") {
  return items.map((t) => new Paragraph({
    numbering: { reference: ref, level: 0 },
    spacing: { before: 0, after: 60, line: 264 },
    children: runs(t),
  }));
}
const border = { style: BorderStyle.SINGLE, size: 4, color: GREY };
const borders = { top: border, bottom: border, left: border, right: border };

function cell(text, width, o = {}) {
  const lines = Array.isArray(text) ? text : String(text).split("\n");
  return new TableCell({
    width: { size: width, type: WidthType.DXA },
    borders,
    shading: o.fill ? { fill: o.fill, type: ShadingType.CLEAR, color: "auto" } : undefined,
    margins: { top: 60, bottom: 60, left: 100, right: 100 },
    children: lines.map((l) => new Paragraph({
      spacing: { before: 0, after: 40, line: 252 },
      children: runs(l, { size: o.size || 18, bold: o.bold }),
    })),
  });
}
function table(headers, rows, widths, o = {}) {
  const total = widths.reduce((a, b) => a + b, 0);
  const trs = [];
  if (headers) {
    trs.push(new TableRow({
      tableHeader: true,
      cantSplit: true,
      children: headers.map((h, i) => cell(h, widths[i], { fill: HEAD_FILL, bold: true })),
    }));
  }
  for (const r of rows) {
    trs.push(new TableRow({
      cantSplit: true,
      children: r.map((c, i) => cell(c, widths[i], { fill: o.firstColFill && i === 0 ? "F2F2F2" : undefined, bold: o.firstColBold && i === 0 })),
    }));
  }
  return new Table({
    width: { size: total, type: WidthType.DXA },
    columnWidths: widths,
    layout: TableLayoutType.FIXED,
    rows: trs,
  });
}
function plain(lines) {
  const arr = Array.isArray(lines) ? lines : [lines];
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [W], layout: TableLayoutType.FIXED,
    rows: [new TableRow({ cantSplit: true, children: [new TableCell({
      width: { size: W, type: WidthType.DXA }, borders,
      shading: { fill: "E2EFDA", type: ShadingType.CLEAR, color: "auto" },
      margins: { top: 80, bottom: 80, left: 140, right: 140 },
      children: [new Paragraph({ spacing: { before: 0, after: 40 }, children: [new TextRun({ text: "In plain words", bold: true, font: FONT, size: 19, color: "375623" })] }),
        ...arr.map((l) => new Paragraph({ spacing: { before: 0, after: 50, line: 252 }, children: runs(l, { size: 19 }) }))],
    })] })],
  });
}
let numInst = 0;
function numbered(items) {
  numInst += 1; const inst = numInst;
  return items.map((t) => new Paragraph({ numbering: { reference: "numbers", level: 0, instance: inst }, spacing: { before: 0, after: 60, line: 264 }, children: runs(t) }));
}
function spacer(after = 120) { return new Paragraph({ spacing: { before: 0, after }, children: [] }); }
function note(lines) {
  // single-cell shaded box
  return new Table({
    width: { size: W, type: WidthType.DXA },
    columnWidths: [W],
    layout: TableLayoutType.FIXED,
    rows: [new TableRow({
      cantSplit: true,
      children: [new TableCell({
        width: { size: W, type: WidthType.DXA },
        borders,
        shading: { fill: NOTE_FILL, type: ShadingType.CLEAR, color: "auto" },
        margins: { top: 80, bottom: 80, left: 140, right: 140 },
        children: lines.map((l) => new Paragraph({ spacing: { before: 0, after: 50, line: 252 }, children: runs(l, { size: 19 }) })),
      })],
    })],
  });
}

// ---------- numbers for the primary task (20 Nov H.10 noon rates, REPORTED, illustrative) ----------
const R = { USDCNY: 6.655, USDJPY: 160.8, EURUSD: 1.0885, AUDUSD: 0.6615 };   // 30 Nov to 2 Dec spot (research run, E23/E24/E28/E32; REPORTED)
// Practical case 5 (Corporation 5, Europe): EUR reserve >= USD 250,000; CNY 1,000,000 supplier; JPY 50,000,000 lease
const eurEur = 235000;                                   // 4 x 50,000 + 1 x 35,000: stays above USD 250,000 down to EUR/USD 1.064
const eurUsd = eurEur * R.EURUSD;
const eurTickets = 5;
const cnyCny = 1000000;
const cnyUsd = cnyCny / R.USDCNY;
const cnyTickets = Math.ceil(cnyCny / 500000);
const jpyUsd = 50000000 / R.USDJPY;
const jpyTickets = Math.ceil(50000000 / 15000000);
const totalUsd = cnyUsd + jpyUsd + eurUsd;
const tickets = cnyTickets + jpyTickets + eurTickets;
const f0 = (n) => Math.round(n).toLocaleString("en-US");
const sens = jpyUsd * 0.01;
const dragAud = (10 / (10000 * R.AUDUSD)) * 100;
const dragJpy = (10 / (15000000 / R.USDJPY)) * 100;
console.log({ cnyCny, cnyTickets, jpyUsd, jpyTickets, eurUsd, eurTickets, totalUsd, tickets, share: totalUsd / 5e6, sens, dragAud, dragJpy });

// ---------- content ----------
const body = [];

// Title block
body.push(new Paragraph({
  spacing: { before: 0, after: 60 },
  children: [new TextRun({ text: "BAFI3182 ASM2 and ASM3", font: FONT, size: 20, color: "595959", bold: true })],
}));
body.push(new Paragraph({
  spacing: { before: 0, after: 80 },
  children: [new TextRun({ text: "Plan and timeline for team discussion", font: FONT, size: 40, bold: true, color: NAVY })],
}));
body.push(p("Practical case 5, Corporation 5 (Europe), USD 5 million (the case changed from case 3 on 2 December 2026). Prepared on 1 December 2026 (ICT) as a discussion draft and updated on 2 December. Items marked **to confirm** are not settled and are listed in section 2.", { run: { size: 20, color: "595959" }, after: 160 }));

body.push(note([
  "**Changes on 2 December 2026.** (1) The team's real case is **Practical case 5, Corporation 5 (Europe)**: a EUR reserve worth at least USD 250,000 (EUR is the local currency), CNY 1,000,000 for a supplier in China, and JPY 50,000,000 for leases in Japan; the deal limits are unchanged. (2) Trading ends at **12:00 ICT on Tuesday 8 December**, so the RBA decision (10:30) falls inside the window. (3) The lecturer asks for **as many transactions as possible** based on the strategy: 15 speculative trades is a floor. (4) Buy and sell only, no shorting. (5) The research verdicts of 2 December are in section 6.4.",
]));
// 1 Summary
body.push(h1("1. The plan in one page"));
body.push(...bullets([
  "**Two assignments, one deadline.** ASM2 (individual report on each member's assigned pair) and ASM3 (team trading report plus an individual interview) are both due **Friday 18 December 2026, 11:59 PM ICT**, each at 20% of the course and 1,000 words.",
  "**One analysis, used twice.** Each member writes a one-page **view card** for their pair before trading starts. The card is the core of that member's ASM2 forecast, the written macro view the lecturer expects before any trade, and the source of every trade note. ASM2 text itself stays in each member's own repository.",
  "**New to trading? Read Appendix C first, then follow Appendix D.** Appendix C explains currency pairs, buying and selling, profit and loss, stops and targets, and the chart tools, with worked examples. Appendix D is the step-by-step guide from view card to logged trade, including setting up R, the app and TradingView.",
  "**A proposed strategy is ready to discuss.** Section 6 pitches a hedging block for the three required purchases (about 14% of the account under case 5), two to four macro theses (CNY, JPY, EUR, and an AUD event trade) capped at about a fifth of the account, and USD cash for the rest, with loss limits and exposure caps.",
  "**Marks reward process, not profit.** The lecturer's Trading FAQ says marks go to research quality, justified decisions, a consistent strategy and critical reflection. A weak result with a documented, sound strategy can still score well.",
  "**The trading window is short and fixed.** Official performance starts at the platform reset (8 a.m. Wednesday 2 December in the lecturer's example, **to confirm**) and ends at the end of our own Week 7 class on **Tuesday 8 December** (class end time to confirm): about five trading days. The significant event we analyse must fall inside that window, so the FOMC and US CPI (10 December) are out.",
  "**Submission target: Thursday 17 December**, one day before the deadline. ASM3 needs three files: the report, the Trade Notes export and the Transaction history export. A missing export costs 20% of the total score.",
]));
body.push(spacer(60));
body.push(h2("What we need to decide tonight"));
body.push(table(
  ["#", "Decision", "Why it cannot wait"],
  [
    ["1", "Each member's pair, and who writes which card tonight", "Cards must exist before the first official trade"],
    ["2", "Platform reset time for our group; who creates the team account (only the team lead can)", "Performance counts from the reset; one account is allowed for the whole team"],
    ["3", "Roles: integrator, data and evidence owner, referencing owner (section 9)", "One writer per file keeps the repository clean"],
    ["4", "Accept or change the strategy and allocation pitch (section 6), then settle D1 to D8 (section 7)", "They must be fixed before the first official trade"],
    ["5", "Questions to send the lecturer (section 7)", "Several answers change the word count, the fee arithmetic and the trade count"],
    ["6", "Our Week 7 class end time on Tue 8 Dec", "Decides whether the RBA decision (10:30) falls inside our window"],
  ],
  [500, 5000, 4138],
));

// 2 Assumptions
body.push(spacer(120));
body.push(h1("2. Facts not yet confirmed"));
body.push(note([
  "**Reset time and group.** The lecturer's example was 8 a.m. Wednesday 2 December; the time zone and whether it applies to every tutorial group are unconfirmed.",
  "**The USD 10 fee.** The \"How to trade\" deck says USD 10 per transaction; whether it applies to this case is unconfirmed. This plan assumes it applies and says so wherever a cost appears.",
  "**Case versus deck.** The case sets 15 speculative transactions and the deal limits used here (CNY 500,000 and JPY 15 million maximum). The deck says 5 transactions, CNY 200,000 and JPY 20 million. We follow the case until the lecturer says otherwise.",
  "**Event calendar.** Section 8 gives each event's time in ICT, what the market expected on 2 December, the official page and what to ask Claude. The US CPI date is confirmed by the BLS; check the others on the linked official pages, and the expectations the day before.",
  "**Referencing style.** The brief says only \"the required referencing style\". RMIT Harvard is assumed.",
  "**Rates in section 6.** They are 20 November Federal Reserve H.10 noon rates taken from an extract that has not yet been read in full. They are illustrations, not platform quotes.",
]));

// 3 The assignments
body.push(spacer(120));
body.push(h1("3. The two assignments side by side"));
body.push(table(
  ["", "ASM2: FX market analysis", "ASM3: Group trading report"],
  [
    ["Type", "Individual report on the member's assigned pair", "Group report (team of 3 to 4) plus an individual interview in the Week 7 class"],
    ["Due", "Friday 18 December 2026, 11:59 PM ICT, Word file via Turnitin", "Friday 18 December 2026, 11:59 PM ICT, three files via Turnitin"],
    ["Length", "1,000 words (+10%); the AI evidence appendix is not counted", "1,000 words (+10%, ceiling 1,100); 5% of the mark is deducted for every extra 100 words beyond 1,100"],
    ["What it asks", "Task 1: at least two years of history, with the three most significant movements each explained using determinants and data.\nTask 2: a three-month forecast built with at least two generative AI tools, tested against theory and current data, plus an individual reflection journal.", "Executive Summary (one paragraph), Trading Strategy, Trading Performance Evaluation (one significant event during the trading period), Conclusion, References. It builds on ASM2 but must not repeat the detailed forecast."],
    ["Marking", "100 points: historical data analysis 30; AI insights (#AoL4) 25; reflection on human-AI collaboration 25; structure, clarity and rigour 20. No criterion rewards forecast accuracy.", "80 marks, four criteria of 20: interlinkages of local, national and global dynamics (linked to the Executive Summary); trading strategy; performance analysis; written expression. The interview is a further 20% of ASM3."],
    ["Evidence", "Prompts, transcripts and screenshots of the AI work (appendix)", "Trade Notes and Transaction history exports from the platform; trade-log; screenshots of the event window"],
    ["Where it lives", "Each member's own ASM2 repository", "The team repository (this one)"],
  ],
  [1300, 4169, 4169],
  { firstColFill: true, firstColBold: true },
));
body.push(spacer(60));
body.push(p("The ASM2 brief says the analysis may be reused for ASM3 trading, so ASM2 has to be ready before trading starts, not after. That is the reason the plan front-loads the forecast."));

// 4 View cards
body.push(h1("4. How the two connect: the view card"));
body.push(p("A view card is one page per member and pair, written before the reset and kept as a dated record. The template is in `cards/_template.md`. It holds:"));
body.push(...bullets([
  "the **view** (direction, confidence) and the **macro drivers**, each with a dated source: policy rate path, inflation, growth and employment, risk sentiment or intervention;",
  "a one-line **local, national and global chain**;",
  "the **dated catalysts** inside the window and what the market already expects, so a surprise can be told from an anticipated move;",
  "the **FX theory** used (interest differentials, PPP, carry, intervention) and one condition under which it would fail;",
  "the **trade rule**: size inside the deal limit, entry, stop, target, maximum share of the account at risk, and what would prove the view wrong;",
  "an append-only **change log**: any change of view is a new dated entry with its reason.",
]));
body.push(spacer(40));
body.push(table(
  ["Card section", "Use in ASM2 (own repository)", "Use in ASM3 (team report)"],
  [
    ["View and drivers", "The forecast and its test against theory and current data", "The expectations that shaped the strategy: named, not repeated"],
    ["Local, national, global chain", "Determinants behind past movements and the forecast", "The Executive Summary (criterion 1)"],
    ["Dated catalysts and priced expectation", "The current-data check", "Trading calendar; event selection rule (D5); expectation against outcome"],
    ["Trade rule", "Not needed", "Risk management; the stop, target and size fields in each trade note"],
    ["Change log", "Evidence for how the forecast was refined", "Significant adjustments and why; lessons"],
  ],
  [2300, 3669, 3669],
));
body.push(spacer(60));
body.push(note([
  "**Integrity rules.** ASM2 is assessed individually and both assignments go through Turnitin. Members share conclusions through the cards, not ASM2 text. ASM3 names the ASM2 evidence behind each position and cites it as the member's own earlier assessment (RMIT Easy Cite covers this); it does not paste it. Every AI use goes in the ledger (`docs/ai_use_ledger.md`) and on each cover page."
]));

// 5 A3 detail
body.push(spacer(120));
body.push(h1("5. ASM3: report plan and strategy rules"));
body.push(h2("5.1 Structure and word budget (plan v1, target 970 of 1,000)"));
body.push(table(
  ["Section", "Words", "What it must do", "Marking criterion"],
  [
    ["Peer review statement (counted, assumed)", "25", "Say which parts each member completed", "Written expression"],
    ["Executive Summary (one paragraph)", "190", "Return and key outcomes; the chain from a global driver to a national response to a local result; why some views were weighted more than others; written last", "1 and 4"],
    ["1 Trading Strategy", "320", "Pairs and rationale; expectations by reference to ASM2; theory to decision to risk rules, including where a theory failed; the primary task (80 words); adjustments and why", "2, 1, 4"],
    ["2 Trading Performance Evaluation", "350", "One event: date and time, what was expected, what happened; the effect on the pairs and on our P&L; lessons backed by our own trade data", "3 and 4"],
    ["3 Conclusion", "70", "Answer the questions in order; say how robust each answer is", "4"],
    ["Headings (counted)", "15", "", ""],
    ["Total", "970", "", ""],
  ],
  [2700, 800, 4938, 1200],
));
body.push(spacer(60));
body.push(p("The brief excludes only the cover page, contents, abbreviations, appendices and references from the count. It does not name the Executive Summary or the peer review statement. The author decided the Executive Summary is not counted, but until the lecturer confirms (question Q2), every draft is counted both ways and kept under 1,000 with the Executive Summary included."));

body.push(h2("5.2 Trading rules we will hold ourselves to"));
body.push(...bullets([
  "**Macro sets the direction, technical analysis sets the zones.** Every trade starts from a written macro view on a card, which decides the pair and the direction. Technical analysis then marks the buy and sell zones, stops and targets (section 6.5). No trade is taken against the card's direction, whatever the chart shows.",
  "**Two or three theses, not fifteen ideas (D1).** The 15 speculative transactions are entries, additions and exits within two or three theses. No trade exists only to reach the count; the FAQ names that as a mistake.",
  "**Every trade has a note** with the fields in appendix B, including the macro driver and the card it comes from.",
  "**Trade across the whole window.** Positions are managed throughout, not only in class. Do not leave trades to the last hours of the last class: rates move fast and heavy traffic can block orders.",
  "**One account, one voice.** Before placing an order, post the pair and thesis in the team chat, then check Order History, because a fill can take minutes to appear. Log the trade in your own file straight after the fill.",
  "**Evidence daily.** Export Trade Notes and Transaction history to `data/` every day, and screenshot prices around any large move with the time visible. Record any platform fault with its time and tell the lecturer at once.",
  "**Every trade goes through USD.** The platform does not allow trades between two non-USD currencies. Moving from JPY to EUR takes two tickets (sell JPY for USD, then buy EUR), so two fees and two fills. Every position is therefore a view on that currency against the dollar, and theses that all sell USD are partly one bet (the net USD short cap in section 6.7).",
  "**Honest accounting.** P&L, return and costs come only from the exports, computed by script. A number with no source row does not enter the report.",
]));

// 6 Strategy and allocation pitch
const T = { CNY: 500000 / R.USDCNY, JPY: 15000000 / R.USDJPY, EUR: 50000 * R.EURUSD, GBP: 50000 * 1.3104, AUD: 100000 * R.AUDUSD };
const alloc = {
  T2: 4 * T.JPY, T3: 6 * T.EUR, T4: 3 * T.AUD, T1: 2 * T.CNY, RES: 250000,
};
const specGross = alloc.T2 + alloc.T3 + alloc.T4 + alloc.T1;
const pc = (n) => (n / 5e6 * 100).toFixed(1) + "%";
const usdCash = 5e6 - totalUsd - specGross - alloc.RES;
console.log({ T, alloc, specGross, usdCash });

body.push(spacer(80));
body.push(h1("6. Proposed strategy and portfolio allocation (pitch for discussion)"));
body.push(note([
  "**Status of this section.** This is a starting proposal, not a decision. Each thesis must be replaced or confirmed by the pair owner's own ASM2 forecast and card tonight. The macro figures are research leads (tagged REPORTED in `docs/ASM3_evidence_log.md`) until a member reads the source; the rates are 20 November H.10 values, not platform quotes. Levels for stops and targets are set from live platform prices, not from this document.",
]));
body.push(spacer(80));
body.push(p("New to trading? Appendix C explains every term used below, with worked examples. Each subsection also starts with a short **In plain words** box."));
body.push(h2("6.1 The idea in three sentences"));
body.push(plain("We have USD 5 million of practice money. Part of it must buy three currencies the company needs (the required task). A small part is used for bets on which way currencies will move, based on our reading of the economy. Most of the money stays in US dollars; because the account is counted in dollars, that part cannot gain or lose."));
body.push(spacer(60));
body.push(p("Corporation 5 is a European company that must hold a EUR reserve and buy CNY and JPY for payments, so the portfolio has two parts that are judged differently: a **hedging block** that buys the required currencies at the lowest cost, and a small **speculative block** of two to four macro theses, each traded in several capped tickets. Most of the account stays in USD, which is the base currency and therefore carries no exchange risk in the account's own terms. Every speculative position comes from a written view on a card, is sized so that a wrong view costs little, and is closed or reviewed around a dated catalyst inside the window."));
body.push(h2("6.2 Macro snapshot as at 1 December 2026 (leads, to be verified)"));
body.push(plain(["This table is the economic weather report for each country.", "The key idea: when a central bank raises its interest rate, or the market expects it to, its currency usually gets stronger, because investors earn more by holding it. Central banks raise rates to fight inflation, so inflation figures matter too.", "Prices move most when news differs from what was expected (a surprise). News that everyone expected is usually already in the price."]));
body.push(spacer(60));
body.push(table(
  ["Economy", "Policy rate and next step", "Inflation", "Pair level, 1 Sep to 20 Nov"],
  [
    ["United States", "3.75 to 4.00% after a September hike; a 25 bp hike on 9 December is priced as near-certain", "CPI 3.7% (September)", "DXY up about 4.5 to 4.9% since 1 September"],
    ["Euro area", "Deposit rate 2.50%; Council split on whether tightening is enough; December hike widely expected (17 Dec, after the window)", "HICP 4.0% (October, Eurostat)", "EUR/USD 1.1593 to 1.0981"],
    ["Japan", "About 1.25%; BoJ guiding to further hikes; next meeting 17 to 18 Dec (after the window)", "CPI 2.3% (October)", "USD/JPY 160.03 to 158.76; press describes 160 as the intervention line"],
    ["China", "Overnight 1.25%, one-year LPR 3.00%; no scheduled meeting; daily fixing", "CPI 0.7% (October, NBS)", "USD/CNY 6.7202 to 6.6770; the 27 Nov fixing was reported weaker than estimates"],
    ["Australia", "4.85% after a November hike (vote 6 to 3); a December pause is expected by one bank; decision 8 Dec, inside the window", "Not retrieved", "AUD/USD 0.7161 to 0.6639"],
    ["United Kingdom", "4.00% after a November hike (vote 8 to 1); next decision 17 Dec (after the window)", "CPI 3.5%", "GBP/USD about 1.353 to 1.3104"],
  ],
  [1500, 3700, 1800, 2638],
));
body.push(spacer(40));
body.push(p("The common shock named by the BoE and the RBA is a Middle East conflict that has pushed up energy prices. The US dollar has strengthened against every currency in the case since September, and the US hike on 9 December is already priced, so a further move in the dollar inside the window needs a **surprise**, not the decision itself."));

body.push(h2("6.3 Proposed allocation of the USD 5,000,000 account"));
body.push(plain([`Think of the account as a pie: about ${(totalUsd / 5e6 * 100).toFixed(0)}% for the required purchases, about 21% for bets spread over four ideas, 5% held back for new ideas, and about 60% left in dollars.`, "Each order has a maximum size set by the case (for example JPY 15 million, about USD 94,000), so one bet is a handful of these orders, not one big order."]));
body.push(spacer(60));
body.push(table(
  ["Block", "Purpose", "Maximum gross notional", "Share of account", "How it is built"],
  [
    ["Hedging block (primary task)", "Buy the EUR reserve, the CNY supplier payment and the JPY lease money at the lowest cost; held to the end of the window", `USD ${f0(totalUsd)}`, pc(totalUsd), `${tickets} tickets: EUR ${eurTickets}, CNY ${cnyTickets}, JPY ${jpyTickets}`],
    ["T1 CNY (author's ASM2 pair)", "Small tactical view around the PBoC fixing", `USD ${f0(alloc.T1)}`, pc(alloc.T1), `Up to 2 tickets of CNY 500,000 (about USD ${f0(T.CNY)} each)`],
    ["T2 JPY", "Main directional thesis: yen strength from a stretched level", `USD ${f0(alloc.T2)}`, pc(alloc.T2), `Up to 4 tickets of JPY 15 million (about USD ${f0(T.JPY)} each), scaled in`],
    ["T3 EUR", "Event-driven around US data and the ECB expectation", `USD ${f0(alloc.T3)}`, pc(alloc.T3), `Up to 6 tickets of EUR 50,000 (about USD ${f0(T.EUR)} each)`],
    ["T4 AUD", "One event trade on the RBA decision (8 Dec)", `USD ${f0(alloc.T4)}`, pc(alloc.T4), `Up to 3 tickets of AUD 100,000 (about USD ${f0(T.AUD)} each)`],
    ["Reserve for adjustments", "A new thesis only after new information (for example GBP)", `USD ${f0(alloc.RES)}`, pc(alloc.RES), "Released by team agreement, recorded in the decisions log"],
    ["USD cash", "Base currency; no exchange risk in account terms", `at least USD ${f0(usdCash)}`, pc(usdCash), "Remainder"],
  ],
  [1700, 2600, 1600, 1000, 2738],
));
body.push(spacer(40));
body.push(p("The deal limits cap each ticket at roughly USD 55,000 to 95,000, so no single order can move the account by much. Speculative size is controlled by the **number of tickets** and by the risk rules in section 6.7, not by one large order. A cap of about one fifth of the account in speculation keeps the attention on reasoning, which is what is marked."));

body.push(h2("6.4 The theses"));
body.push(plain(["**T1 CNY:** China's central bank sets a reference rate every morning and keeps the yuan in a narrow range. We do not expect a big move; we mainly use this to pick good moments to buy the yuan the company needs.", "**T2 JPY:** the yen has been very weak. Japan's central bank is raising rates, and the government has stepped in before around this level. We think the yen is more likely to strengthen, so we buy yen. On screen that means USD/JPY going **down**. The risk: strong US data can push the dollar up again.", "**T3 EUR:** inflation in Europe is high and the European Central Bank is expected to raise rates on 17 December. We lean towards a stronger euro, but mostly trade short reactions to US data releases.", "**T4 AUD:** Australia's central bank decides on 8 December. We do nothing before it. Afterwards, only if the decision or its message is a hawkish surprise (AUD up) do we buy AUD; we cannot bet on a fall, because the assignment allows buying and selling only."]));
body.push(spacer(60));
body.push(table(
  ["Thesis", "View and macro case", "Theory, and where it may fail", "Catalysts in the window", "Trade plan"],
  [
    ["T1 CNY (USD/CNY)", "CNY has firmed since September, but the PBoC appears to lean against further strength through the fixing; Chinese inflation is low (0.7%) and the rate gap with the US favours the dollar. Expect a narrow, managed range rather than a trend.", "Managed exchange rate and intervention. Fails if the PBoC changes its tolerance (a sharp move in the fixing or the counter-cyclical factor).", "Daily fixing about 08:15 ICT", "Small: fade moves far from the fixing, close within days. Its main use is timing the CNY primary tickets."],
    ["T2 JPY (USD/JPY lower)", "USD/JPY sits near 159 to 160, a level the press calls the intervention line; the BoJ is guiding to more hikes while the US hike is priced. Upside for USD/JPY looks limited and the downside is abrupt (intervention, carry unwind as in August 2024).", "Interest differentials and carry favour USD/JPY higher, which is the risk to this view; carry is negatively skewed (Daniel, Hodrick and Lu 2017; BIS Bulletin No. 90). Fails if US data surprise strongly upward.", "US jobs (4 Dec), official comments on the yen; positioning before the FOMC (10 Dec, after our window)", "Scale in over two to four tickets on strength in USD/JPY; one stop for the whole thesis; take profit in steps on a sharp fall."],
    ["T3 EUR (EUR/USD)", "Euro inflation (4.0%) is above US inflation (3.7%) and an ECB hike is widely expected for 17 December, after a 5% fall in EUR/USD. Lean modestly long EUR, but trade mainly the US data surprises.", "Relative interest rates and expectations: a hike that is already priced should not move the rate. Fails if the US surprises hawkishly or euro-area fiscal risk returns.", "US jobs (4 Dec), ECB speakers and the November flash HICP", "Small starting position; add or cut after each US release according to surprise against consensus; close event positions within a day or two."],
    ["T4 AUD (AUD/USD)", "The RBA hiked in November but dropped its tightening bias; a pause is expected in December.", "Expectations and surprise: only the gap between the decision or guidance and what was priced moves the rate.", "RBA, Tue 8 Dec, 10:30 ICT (only if our class ends after it)", "No position before the decision; buy AUD only on a hawkish surprise, with up to three tickets, and sell before the window ends (only if our class ends after 10:30). A dovish result: stay out."],
  ],
  [1200, 2700, 2200, 1500, 2038],
));
body.push(spacer(40));
body.push(p("**Fit with our members' ASM2 pairs.** The default set uses CNY (the author's ASM2 pair) and the three case currencies plus AUD, because AUD has the only central bank decision inside the window. If a member's ASM2 pair is GBP/USD or another pair, that member's card replaces the closest thesis here. Two to three theses are enough; four is the maximum."));
body.push(note([
  "**Research update, 2 December 2026** (`docs/ASM3_pair_outlook_20261202.md`; evidence rows E12 to E33). Verdicts for the window to Tue 8 Dec, buy and sell only:",
  "**T1 CNY: buy CNH** (medium). Exporter conversion and a fixing that still edges lower; the PBoC slows the move but does not reverse it. 3 months: 6.60 (forward about 6.61).",
  "**T2 JPY: buy JPY, small** (low to medium). USD/JPY about 161, where the US and Japan intervened on 31 July; carry favours USD, so the size is cut to 1 to 2 tickets. 3 months: 155.",
  "**T3 EUR: stay in USD** (medium). The ECB hike is fully priced and inflation is falling; the US-German 2-year gap is about 169bp. Required EUR only.",
  "**T4 AUD: stay in USD** (medium). RBA hold priced; Q3 GDP missed. Buy only on a hawkish surprise, and only if our class ends after 10:30 on 8 Dec.",
  "**GBP: stay in USD** (medium). A BoE hike is priced more firmly than economists expect.",
  "The December Fed hike is about 98 to 99% priced, so US payrolls (Fri 4 Dec, 20:30 ICT, consensus +90K) are the main event inside the window.",
]));

body.push(h2("6.5 Technical layer: buy and sell zones"));
body.push(plain(["The economy tells us **which way** to trade. The chart tells us **at what price**.", "We wait for the price to come back to an area where it has turned before (a zone), trade there, and decide in advance where we give up (the stop) and where we take profit (the target). Appendix C.6 walks through one complete example with numbers.", "All of this can be drawn for free on TradingView, which has a built-in Fibonacci tool. The free daily history from FRED (one rate per day) can be loaded into the team's app for a first check."]));
body.push(spacer(60));
body.push(p("The lecturer discourages trading on technical analysis alone; it is not banned. In this plan the macro view decides **which pair and which direction**, and technical analysis decides **where to buy and where to sell**. This keeps the strategy macro-led, as the rubric and the Trading FAQ expect, while giving every entry, stop and target a level the team can name and defend."));
body.push(table(
  ["Tool", "What it gives", "Proposed setting"],
  [
    ["Trend filter", "Whether the chart agrees with the macro direction", "50-period EMA on the 4-hour chart and 20-day EMA on the daily chart. If the chart disagrees with the card, trade half size or wait"],
    ["Support and resistance zones", "Where buyers or sellers have stepped in before", "Swing highs and lows of the last 20 trading days on the daily and 4-hour charts, drawn as zones about 0.25 ATR wide, not single lines"],
    ["Fibonacci retracement and extension", "Pullback zone inside the trend, and targets", "Latest swing in the macro direction: 38.2% to 61.8% retracement is the buy zone (long) or sell zone (short); 127.2% and 161.8% extensions are targets"],
    ["ATR (14, daily)", "Stop distance and position size", "Stop 0.5 ATR beyond the far edge of the zone; number of tickets set so a stop-out stays within the thesis loss limit (section 6.7)"],
    ["RSI (14, 4-hour), optional", "Avoids buying at an extreme", "No new long above 70 and no new short below 30; never used as a signal on its own"],
  ],
  [2100, 3000, 4538],
));
body.push(spacer(40));
body.push(...bullets([
  "**A zone needs confluence.** A buy or sell zone counts only where at least two tools agree (for example a support zone inside the 38.2% to 61.8% retracement).",
  "**Entry.** Enter in tickets inside the zone, in the card's direction only. Scale in: the first ticket at the zone's near edge, further tickets deeper in the zone.",
  "**Stop and target.** Stop 0.5 ATR beyond the zone; first target at the next opposing zone or the 127.2% extension; reward to risk at least 1.5 to 1, or no trade. Take part of the position at the first target and move the stop to the entry price.",
  "**Events come first.** Zones are redrawn after every scheduled release. No zone entry in the 30 minutes before a release; after a surprise, the new swing defines the new zones.",
  "**CNY is different.** USD/CNY is managed around the daily fixing, so its zones are set by the distance from the fixing (and the trading band) rather than by Fibonacci levels.",
  "**Record.** Each note gives the zone, the tools that agreed and the stop and target levels; a chart screenshot with the zones and the time visible is saved as `data/screenshots/<initials>_<yyyymmdd_hhmm>_<pair>.png`. Zones are drawn on **TradingView's free charts** (Fibonacci retracement tool, horizontal lines, EMA, RSI and ATR indicators; the free plan limits how many indicators fit on one chart), and the screenshot comes from its camera button. **Data:** the only free download available to the team is FRED (the Federal Reserve's daily H.10 rates: one rate per day, updated weekly). The team's zone finder app (`trading/app/`) downloads it with one button and gives a first set of zones, an ATR and the money per ticket; because it has no daily highs and lows, its stop buffer is 1.0 ATR instead of 0.5. The final levels are drawn on TradingView's free live chart, which also shows today's price.",
]));
body.push(spacer(40));
body.push(p("**Report use and critique.** The Trading Strategy section gives the technical layer one or two sentences: macro chose the direction, zones chose the price. Performance Evaluation tests it with our own data: compare each fill with the price at the time the card was written, and count how many stops and targets came from zones that held. The evidence that technical rules make money in currency markets is mixed and unstable, and the window is about seven trading days, so the report treats the zones as an execution and risk tool, not as a forecast. A peer-reviewed source on technical analysis in FX is added to the fetch list (row 25) for that critique."));
body.push(h2("6.6 Primary task execution (hedging block)"));
body.push(plain(`We need to buy about USD ${f0(totalUsd)} of euro, yuan and yen (case 5). Each order has a size limit, so this takes at least ${tickets} orders. Fees are tiny next to the effect of the exchange rate moving, so what matters is buying at good moments: yen and yuan early, euro spread out, all done by Monday 7 December.`));
body.push(spacer(60));
body.push(p("Case 5 requires at least 5% of the USD in the local currency, EUR (about USD 250,000), CNY 1,000,000 for a supplier in China and JPY 50,000,000 for lease payments in Japan, all at the lowest possible cost. The deal limits force several tickets per currency."));
body.push(table(
  ["Currency", "Need", "Deal limit per ticket", "Tickets", "USD cost at 1 to 2 Dec rates (illustration)"],
  [
    ["EUR (reserve, local currency)", `At least USD 250,000: EUR ${f0(eurEur)} (4 of 50,000 and 1 of 35,000) keeps a margin if the euro dips`, "EUR 10,000 to 50,000", String(eurTickets), `USD ${f0(eurUsd)} at ${R.EURUSD}`],
    ["CNY (supplier in China)", "CNY 1,000,000 (bought as CNH)", "CNY 100,000 to 500,000", String(cnyTickets), `USD ${f0(cnyUsd)} at ${R.USDCNY}`],
    ["JPY (leases in Japan)", "JPY 50,000,000 (15m, 15m, 15m, 5m)", "JPY 5 million to 15 million", String(jpyTickets), `USD ${f0(jpyUsd)} at ${R.USDJPY}`],
    ["Total", "", "", String(tickets), `USD ${f0(totalUsd)} (${(totalUsd / 5e6 * 100).toFixed(1)}% of the account)`],
  ],
  [1200, 2700, 2000, 1200, 2538],
));
body.push(spacer(60));
body.push(...bullets([
  `**Fees.** If USD 10 applies to each ticket, the primary task costs at least USD ${tickets * 10} in fees. Timing matters far more: a 1% move in USD/JPY changes the USD cost of the JPY leg by about USD ${f0(sens)}.`,
  `**Fee drag by ticket size.** USD 10 is ${dragAud.toFixed(2)}% of a minimum AUD ticket (AUD 10,000 at ${R.AUDUSD}) but ${dragJpy.toFixed(3)}% of a maximum JPY ticket. Size each speculative ticket with that in mind.`,
  "**Method (D2).** Use the fewest tickets the limits allow, direct USD legs, and tag each ticket PRIMARY with the reason for its timing. For CNY, note the time against the PBoC fixing, about 08:15 ICT. For the EUR reserve, check after each ticket that the total is still worth at least USD 250,000.",
  "**Benchmark (D3).** Total USD paid including fees and the average rate per currency, compared with buying everything at the first available ask after the reset.",
  "**Why timing is a decision.** A known payment is an exposure. Buying now fixes the USD cost; waiting is a speculative stance even though the purchase is required. The report separates this scenario block from speculation when it evaluates performance.",
  "**Not stated in the case:** payment dates, a measure of \"lowest possible cost\", whether currency bought for payment counts in the account value, and whether primary deals count towards the 15. These are lecturer questions.",
]));
body.push(spacer(40));
body.push(p("**Proposed timing (for D2, updated for case 5 and the research of 2 December).** The eleven tickets are the minimum the limits allow, so spreading them adds no fees. Trading ends at 12:00 ICT on Tuesday 8 December. The order follows the research verdicts:", { keepNext: true }));
body.push(...bullets([
  "**JPY first (Wed 2 to Thu 3 Dec, 4 tickets).** USD/JPY is about 161, where Japan and the US intervened in July, and the research expects the yen to strengthen. Waiting would be a bet against our own view. The JPY bought here is also a long-JPY position, so it counts towards the JPY exposure cap in section 6.7.",
  "**CNY early (Wed 2 to Thu 3 Dec, 2 tickets of CNH 500,000).** The research expects the yuan to strengthen into December on exporter conversion, so buying early fixes the cost; two fixings spread the risk of one bad print.",
  "**EUR spread over the window (5 tickets, finished by Mon 7 Dec).** The research expects EUR/USD flat to lower (stay in USD), so spreading the reserve purchase is defensible: one or two tickets early to fix part of the cost, the rest after the US jobs report (Fri 4 Dec, 20:30) and on Monday, never left to Tuesday morning.",
  "**Every ticket** is tagged PRIMARY with its timing reason and compared with the D3 benchmark. Every ticket is a USD leg (the platform has no cross trades), and if the platform spread changes during the day, trade when it is narrowest.",
]));

body.push(h2("6.7 Risk rules (proposed values for D4)"));
body.push(plain("These are the safety rules. Each idea can lose at most USD 10,000 before we close it. All bets together can lose at most USD 25,000 before we stop and talk as a team. Every trade has its exit prices written down before anyone clicks."));
body.push(spacer(60));
body.push(table(
  ["Rule", "Proposed value", "Reason"],
  [
    ["Loss limit per thesis", "USD 10,000 (0.2% of the account); the stop is placed so the whole thesis cannot lose more", "A wrong view should cost little; the marks reward the process"],
    ["Loss limit for all speculation", "USD 25,000 (0.5% of the account); if reached, stop new trades and review as a team", "Prevents chasing losses and emotional trades (FAQ common mistakes)"],
    ["Exposure cap per currency", "JPY at most 15% of the account including the primary purchase; any other currency at most 10%", "The JPY payment and the T2 view point the same way"],
    ["Net USD short cap", "At most 15% of the account across all theses", "T2 and T3 both sell USD, so they are partly one bet on the dollar"],
    ["Event rule", "No new position in the 30 minutes before a scheduled release unless the card says why", "The expectation priced at entry must be known"],
    ["Stop and target", "Written in the trade note before the order", "Rubric 2 asks for sound risk management"],
  ],
  [2300, 4200, 3138],
));

body.push(h2("6.8 How the transactions add up"));
body.push(plain("The case asks for at least 15 speculative trades, and the lecturer now asks for as many as possible, based on our strategy and analysis, until 12:00 ICT on Tuesday 8 December. So 15 is a floor: we take every valid zone entry and planned exit in the cards' direction, but never a trade only to raise the count."));
body.push(spacer(60));
body.push(table(
  ["Block", "Planned orders", "Count"],
  [
    ["Hedging block", "EUR 5, CNY 2, JPY 4", `${tickets} (tagged PRIMARY)`],
    ["T1 CNY", "1 to 2 entries, 1 to 2 exits", "2 to 4"],
    ["T2 JPY", "2 to 4 entries, 1 to 2 exits", "3 to 6"],
    ["T3 EUR", "Two or three event trades, each with an entry and an exit", "4 to 6"],
    ["T4 AUD", "Entry and exit after the RBA decision", "2 to 3"],
    ["Speculative total", "Before any reserve trades", "11 to 19 at the base plan; aim for 25 or more by trading every valid zone, since the lecturer asks for as many as possible"],
  ],
  [2300, 4800, 2538],
));
body.push(spacer(40));
body.push(p("Whether exits count towards the 15 is unconfirmed (Q16). Until the lecturer answers, the team aims for at least 15 speculative **entries** across the window, each with its own reason, rather than relying on exits. No order is placed only to reach the count."));

body.push(h2("6.9 Why this should score well, and its weak points"));
body.push(...bullets([
  "**Criterion 1 (interlinkages):** each thesis runs from a global driver (the US rate path and the strong dollar, the energy shock) through a national policy response (BoJ, ECB, RBA, PBoC) to a local result (Corporation 5's cost of its EUR reserve and its CNY and JPY payments).",
  "**Criterion 2 (strategy):** every position names its ASM2 evidence, its theory, the expectation priced at entry and its risk rule, and states where the theory may fail. The technical zones make the risk rules concrete and can be tested against our own fills.",
  "**Criterion 3 (performance):** the event rule (D5) and the separate hedging and speculative blocks make the event's P&L effect measurable from the exports.",
  "**Weak points to discuss:** the window is about seven trading days, so most moves will be noise against a three-month view (random-walk evidence, Cheung et al. 2019); the JPY thesis fights positive carry; the CNY thesis depends on reported fixing behaviour that is not yet verified; and the default set may not match our ASM2 pairs.",
]));

// 7 Decisions and questions
body.push(spacer(80));
body.push(h1("7. Decisions and questions"));
body.push(h2("7.1 Pre-trading decisions D1 to D8 (defaults from the plan)"));
body.push(table(
  ["ID", "Decision", "Default proposed"],
  [
    ["D1", "Pairs and number of theses", "Two or three theses, each built on a named macro analysis from a member's ASM2; transactions are entries, additions and exits within them"],
    ["D2", "Primary-task method", "Fewest tickets the limits allow (11 for case 5: EUR 5, CNY 2, JPY 4), direct USD legs, each tagged PRIMARY with the timing reason; timing proposed in section 6.6"],
    ["D3", "Cost measure and benchmark", "Total USD paid including fees and average rate per currency, against buying everything at the first ask after the reset; state the fee assumption"],
    ["D4", "Risk rules", "Values proposed in section 6.7: loss limits per thesis and in total, exposure caps per currency and for net USD, stops and targets in every note"],
    ["D5", "Event selection rule", "The one event inside our window with the largest price move in a traded pair or the largest P&L change, and with a dated expectation available"],
    ["D6", "Trade note template", "The fields in appendix B"],
    ["D7", "Who trades what", "One member per thesis; a short log of any conflicting orders"],
    ["D8", "Evidence capture", "Daily exports to `data/`; time-stamped screenshots of the event window; any fault recorded with its time"],
  ],
  [600, 2600, 6438],
));
body.push(spacer(60));
body.push(h2("7.2 Questions for the lecturer (send tonight)"));
body.push(table(
  ["Q", "Question", "What it changes"],
  [
    ["Q1", "Trading ends with our Week 7 class on Tue 8 Dec (author, 2 Dec): at the class end time or at a set time? Must positions be closed?", "The length of the window and the event choice"],
    ["Q2", "Do the Executive Summary, the peer review statement and compact tables count in the 1,000 words?", "The whole word budget"],
    ["Q5", "Is there a separate interview rubric (the rubric file is labelled A3a)?", "Interview preparation"],
    ["Q6", "Which referencing style is required?", "Every citation"],
    ["Q10", "Does the 8 a.m. Wednesday reset apply to our tutorial group, and in which time zone?", "When official performance starts"],
    ["Q15", "Do the case limits and the 15-transaction minimum apply, or the deck's?", "Ticket sizes and trade count"],
    ["Q16", "What counts as one speculative transaction? Do closing orders and primary deals count towards the 15?", "Trade count"],
    ["Q17", "Does the USD 10 fee apply, and how is \"lowest possible cost\" assessed?", "The primary-task arithmetic and benchmark"],
    ["Q18", "Is the primary task assessed, and under which criterion?", "Where to spend words"],
    ["Q22", "The platform trades the yuan as CNH (offshore), not CNY: does buying CNH meet the CNY 1,000,000 supplier payment?", "Whether the CNY leg of the primary task is met"],
  ],
  [600, 5600, 3438],
));

// 8 Timeline
body.push(spacer(80));
body.push(h1("8. Timeline"));
body.push(p("All times are ICT. Week 6 started on Monday 30 November, Week 7 runs 7 to 11 December and Week 8 runs 14 to 18 December."));
body.push(table(
  ["When", "Phase", "What happens", "Output and check"],
  [
    ["Tue 1 Dec, evening", "Prepare", "Each member writes the ASM2 Task 2 forecast for their pair (two AI tools, evidence saved) and a view card. Team lead creates the platform account. Sync call: pairs, theses, D1 to D8, roles, lecturer questions, repository access, trade-log setup. Practice trades test execution and the fee arithmetic only.", "Cards in `cards/`; D1 to D8 recorded; questions sent"],
    ["Wed 2 Dec, 08:00 (to confirm)", "Reset", "Account returns to USD 5,000,000 and official performance starts. First PBoC fixing about 08:15. Primary tickets placed according to D2.", "First exports taken; trades logged and noted"],
    ["Wed 2 to Fri 4 Dec (Week 6)", "Trade and log", "Trade from the cards. Daily: pull main, log trades, run the log checker, export to `data/`. Fri 4 Dec 20:30: US Employment Situation (November). Any change of view goes in the card's change log. Fit ASM2 Task 1 (chart, three movements) into gaps.", "Daily export; log matches platform"],
    ["Sat 5 to Sun 6 Dec", "Review", "Check whether the platform accepts weekend orders. Review the week: P&L by script, what changed, what the cards now say. Draft ASM2 Task 1 and journal entries.", "Cards updated; Week 7 plan agreed"],
    ["Mon 7 to Tue 8 Dec (Week 7)", "Trade and interview", "Mon 7 Dec: last full trading day; finish the speculative count. Tue 8 Dec 10:30: RBA decision. Trading ends at the end of our Week 7 class on Tue 8 Dec, where the individual interviews also take place. The FOMC (02:00 Thu 10 Dec) and US CPI (Thu 10 Dec 20:30) fall after trading ends.", "Positions managed throughout; evidence kept"],
    ["Right after the class ends", "Lock the evidence", "The data owner exports Trade Notes and Transaction history untouched to `data/` and saves screenshots of the event window. P&L, return and costs are computed by script. Apply D5 to choose the event.", "Both exports saved; evidence-log rows for every number"],
    ["Sat 12 to Sun 13 Dec", "Draft", "Members supply their strategy and event inputs. The integrator drafts Trading Strategy and Performance Evaluation, then the Executive Summary and Conclusion. Nothing is cited until the source is read.", "Draft v1 with word count both ways"],
    ["Mon 14 to Tue 15 Dec", "Edit", "One-voice edit by the whole team; two-way citation check; word count. Each member finalises ASM2: refresh data, state an as-at date, keep the original forecast as v1 and show later changes as dated revisions.", "Report within 1,000 words; ASM2 drafts complete"],
    ["Wed 16 Dec", "Assemble", "Cover page (word count, page count, AI statement), table of abbreviations, peer review form completed and signed by all members, build the .docx and confirm the word count in the built file.", "Built .docx; cover and form complete"],
    ["Thu 17 Dec", "Submit (target)", "ASM3: upload the report, Trade Notes and Transaction history via Turnitin. ASM2: each member uploads their own report. Confirm receipts.", "Submission receipts saved"],
    ["Fri 18 Dec, 23:59", "Deadline", "Buffer only. The plan does not use it.", ""],
  ],
  [1500, 1100, 5038, 2000],
));
body.push(spacer(80));
body.push(h2("Scheduled events and the class-day effect"));
body.push(p("Times are converted to ICT from the official calendars (US Eastern is 12 hours behind ICT; Sydney is 4 hours ahead). The US CPI date is confirmed on the BLS schedule; check the others on the linked pages. A surprise is the gap between the result and what the market already priced, so check the consensus and the market pricing the day before each event (the expected column was gathered on 2 December 2026 from news reports and is not yet in the evidence log)."));
body.push(table(
  ["Event", "When (ICT)", "In our window?", "Expected (as at 2 Dec)", "What would surprise"],
  EVENTS,
  [1750, 1250, 1250, 2700, 2688],
));
body.push(spacer(60));
body.push(p("**Unscheduled risks, any day.** (1) Japanese intervention: USD/JPY near 160 has drawn official warnings three times in 2026 and joint US and Japan intervention in the summer; intervention moves USD/JPY several yen in minutes, so no position against the yen near 160 without a stop. (2) China's year-end Politburo meeting and Central Economic Work Conference (early to mid December; dates not announced) and China's November trade and CPI releases (dates to check)."));
body.push(h2("Sources and what to ask Claude"));
body.push(table(
  ["Event", "Official page (and where to see the expectation)", "Ask Claude the day before", "Ask Claude after the result"],
  EVENT_ASK,
  [1500, 2700, 2719, 2719],
));
body.push(spacer(40));
body.push(p("Write each actual against the expected straight after the release, with a screenshot of the price at the time, so the event chosen under D5 has dated evidence. Our trading ends with our class on Tuesday 8 December, so the candidate events are the US jobs report (Fri 4 Dec) and, if the class ends after 10:30, the RBA decision, plus any unscheduled event (a PBoC fixing surprise or Japanese intervention). The FOMC and US CPI fall after trading ends: they can be discussed as what the market was positioning for, not as the analysed event."));

// 9 Roles
body.push(spacer(80));
body.push(h1("9. Roles"));
body.push(p("Names are to be filled in tonight. A member may hold more than one role, and every member must be able to explain every part in the interview."));
body.push(table(
  ["Role", "Responsibility", "Name"],
  [
    ["Team lead and account owner", "Creates the platform account; shares the one login; first contact for platform faults", ""],
    ["Integrator", "Owns `main` on GitHub; merges pull requests; keeps STATUS and the draft versions; builds the .docx", ""],
    ["Pair owners (one per thesis)", "Write the card; place and note the trades for their thesis (D7); supply their strategy and event inputs", ""],
    ["Data and evidence owner", "Daily exports and screenshots; the P&L script; the evidence-log rows", ""],
    ["Referencing and compliance owner", "References and two-way citation check; word counts; cover page; peer review form; AI ledger", ""],
    ["Interview lead", "Runs a mock interview before Week 7 using the five areas in section 11", ""],
  ],
  [2600, 5638, 1400],
));
body.push(spacer(40));
body.push(p("Working rules for the repository are in `docs/TEAM_SYNC.md`: one writer per file, pull `main` before you start, merge your trade log at least once a day and at the end of every class, and never edit another member's trade-log file."));

// 10 Risks
body.push(spacer(80));
body.push(h1("10. Risks and what we do about them"));
body.push(table(
  ["Risk", "What we do"],
  [
    ["An export is missing or lost at the reset (20% deduction of the total score)", "Export daily; screenshot the platform; take the final exports straight after the class ends and keep them untouched"],
    ["ASM2 and ASM3 text overlaps, or ASM2 text is shared", "Separate repositories; cards carry conclusions only; ASM3 names and cites the ASM2 evidence and does not repeat it"],
    ["Both reports fall due on the same day", "Front-load the cards; ASM2 Task 1 during trading gaps; both submitted on Thursday 17 December"],
    ["The significant event is unknown until trading ends", "Apply the D5 rule; screenshot every large move with the time visible"],
    ["Trades made only on the last day, or made to reach the count", "No trade without a card line and a trade note; spread decisions across the window"],
    ["Conflicting orders on one account", "Post pair and thesis before ordering; check Order History; log straight after each fill"],
    ["Word limit: 1,100 ceiling, 5% off per extra 100 words", "Plan to 970; keep the primary-task table compact; count after every edit, both ways"],
    ["Unconfirmed rules: fee, cost measure, what counts towards 15", "Send the questions tonight; state each assumption in the report; keep a margin above 15 speculative transactions"],
    ["Unread sources or unchecked AI claims", "Nothing is cited until a member has read the source; AI claims are re-checked; every AI use is in the ledger"],
    ["Peer review form incomplete", "Each member writes the parts they completed; the form is signed by all (omission may mean no marks)"],
  ],
  [4200, 5438],
));

// 11 Interview
body.push(spacer(80));
body.push(h1("11. Interview preparation (Week 7, face to face, no notes)"));
body.push(p("Each member must be able to explain the following without notes. The report may only say what every member can defend."));
body.push(...bullets([
  "**Contribution:** the parts they completed (as on the peer review form) and one concrete decision they made.",
  "**Strategy and decisions:** why these pairs, the market view, entry, stop and target rules, and one adjustment with its reason.",
  "**Macro and currency factors:** two or three live drivers per pair, and the local, national and global chain.",
  "**Outcomes:** P&L and return in USD, best and worst trade, costs, and a risk-adjusted view.",
  "**Course concepts:** bid and ask, price maker and taker, spot and forward, hedging versus speculation, PPP, real versus nominal rates, carry trade.",
]));

// 12 Checklist
body.push(spacer(80));
body.push(h1("12. Submission checklist"));
body.push(h2("ASM3 (team)"));
body.push(...bullets([
  "Three files: report (.docx), Trade Notes export, Transaction history export, both exports exactly as exported.",
  "Cover page: word count, page count, AI statement naming each tool and its purpose.",
  "Peer review form completed, listing each member's parts, signed by all.",
  "At least 15 speculative transactions, each with a note; one account used by the whole team.",
  "One significant event analysed in depth, inside the trading period.",
  "Every number traceable to the exports or a dated source; every in-text citation in the reference list and the reverse.",
]));
body.push(h2("ASM2 (each member)"));
body.push(...bullets([
  "Task 1: at least two years of history, three most significant movements each explained.",
  "Task 2: three-month forecast with at least two AI tools; tested against theory and current data; final forecast stated with an as-at date.",
  "Reflection journal; AI evidence appendix (prompts, transcripts, screenshots); word count on the cover page; all AI use referenced.",
]));

// Appendices
body.push(spacer(80));
body.push(h1("Appendix A. View card fields"));
body.push(p("Template: `cards/_template.md`. File name `cards/<initials>_<PAIR>.md`; one writer per file."));
body.push(table(
  ["Field", "Content"],
  [
    ["Header", "Card ID, written date and time (ICT), data as at, horizon, link to the member's own ASM2 section (no pasted text), AI tools used"],
    ["1 View", "Direction and confidence in one sentence"],
    ["2 Macro drivers", "Policy rate path, inflation, growth and employment, risk or intervention, each with a dated source"],
    ["3 Chain", "Local, national and global, one line each"],
    ["4 Catalysts", "Event, date and time (ICT), expected outcome, why it matters"],
    ["5 Theory", "Which theory supports the view and one condition under which it fails"],
    ["6 Priced expectation", "What the market already expects"],
    ["7 Trade rule", "Pair and direction, size per ticket, buy or sell zone and the tools that agree, stop, target, reward to risk, maximum share of the account at risk"],
    ["8 Invalidation", "What would prove the view wrong"],
    ["9 Change log", "Dated changes of view and the reason, append only"],
  ],
  [2200, 7438],
));
body.push(spacer(80));
body.push(h1("Appendix B. Trade note and trade-log fields (D6)"));
body.push(p("Every transaction, including PRIMARY purchases and every closing order, is logged in `trading/trade-log/<initials>.csv` at the time of trading (append only) and gets a trade note on the platform; the Trade Notes export is one of the three submitted files. The ready-to-paste note format is in `trading/skill/fx-ta-analysis/SKILL.md`. The platform exports remain the authority for fills and P&L."));
body.push(table(
  ["Field", "Content"],
  [
    ["Tag", "PRIMARY, or SPEC n of 15"],
    ["Pair, direction, size", "As placed, within the deal limit"],
    ["Date and time (ICT)", "Of the order"],
    ["ASM2 link", "Which card and which ASM2 conclusion"],
    ["Macro driver", "The driver that justifies the trade"],
    ["Dated trigger and source", "The event or data point, with its source"],
    ["Expectation priced", "What the market already expected"],
    ["Stop and target", "Both stated before the trade"],
    ["Size as share of account", "For the risk rule"],
    ["Zone and chart", "Buy or sell zone, the tools that agree, ATR used, chart screenshot file name"],
  ],
  [2600, 7038],
));


// ---------- Appendix C: beginners ----------
{
const ex1 = { amt: 50000, in: 1.0981, up: 1.1031, dn: 1.0931 };
const e1cost = ex1.amt * ex1.in, e1up = ex1.amt * ex1.up - e1cost, e1dn = ex1.amt * ex1.dn - e1cost;
const ex2 = { amt: 15000000, in: 158.76, dn: 156.76, up: 160.76 };
const e2cost = ex2.amt / ex2.in, e2gain = ex2.amt / ex2.dn - e2cost, e2loss = ex2.amt / ex2.up - e2cost;
// zone example (illustrative)
const hi = 160.00, lo = 156.00, rng = hi - lo, atr = 1.20;
const f382 = lo + 0.382 * rng, f50 = lo + 0.5 * rng, f618 = lo + 0.618 * rng;
const stop = f618 + 0.5 * atr, entry = f50, target = lo;
const risk = stop - entry, reward = entry - target;
const tUsdEntry = ex2.amt / entry, tUsdStop = ex2.amt / stop, tUsdTarget = ex2.amt / target;
const lossPerTicket = tUsdEntry - tUsdStop, gainPerTicket = tUsdTarget - tUsdEntry;
const f2 = (n) => n.toFixed(2), f4 = (n) => n.toFixed(4);
console.log({ e1cost, e1up, e1dn, e2cost, e2gain, e2loss, f382, f50, f618, stop, risk, reward, lossPerTicket, gainPerTicket });

body.push(spacer(80));
body.push(h1("Appendix C. Trading basics for beginners (read first)"));
body.push(p("This appendix assumes no trading experience. All prices in the examples are **illustrations**, chosen to make the arithmetic easy; they are not forecasts. Before the reset, every member should place a few practice trades and check that the platform shows what this appendix describes, because platforms label buttons differently."));

body.push(h2("C.1 Reading a currency pair"));
body.push(p("A pair such as **EUR/USD 1.0981** means one euro costs 1.0981 US dollars. The first currency (EUR) is the **base**; the second (USD) is the **quote**. When the number goes **up**, the first currency has become **stronger**."));
body.push(p("**USD/JPY 158.76** means one dollar costs 158.76 yen. Here the dollar comes first, so when the number goes **down**, the **yen** has become stronger. This is the most common beginner mistake: if you expect the yen (or the yuan) to strengthen, you want USD/JPY (or USD/CNY) to **fall**."));
body.push(table(
  ["What we expect", "What the number on screen should do", "What we do"],
  [
    ["Euro gets stronger", "EUR/USD goes up", "Buy EUR (close later with Sell)"],
    ["Yen gets stronger", "USD/JPY goes down", "Buy JPY (close later with Sell)"],
    ["Yuan gets stronger", "USD/CNY goes down", "Buy CNH (close later with Sell)"],
    ["Australian dollar gets weaker", "AUD/USD goes down", "No new trade (we cannot short); sell any speculative AUD we hold"],
    ["Pound gets stronger", "GBP/USD goes up", "Buy GBP (close later with Sell)"],
  ],
  [3000, 3300, 3338],
));
body.push(spacer(40));
body.push(p("**Buy and sell only.** The assignment allows Buy and Sell, not Short or Cover. We **Buy** a currency we expect to strengthen and **Sell** it to close. If we expect a currency to weaken, we cannot bet on that: we stay out, or sell speculative holdings of it. If we expect the dollar to strengthen, we simply stay in USD. The required purchases are never sold to act on a view."));
body.push(p("**The platform's yuan is CNH.** StockTrak trades offshore yuan (CNH), quoted as CNH/USD (about 0.1496 US dollars per yuan), the flip of USD/CNY (about 6.68 yuan per dollar): 1 ÷ 0.1496 ≈ 6.68. On CNH/USD the number going **up** means the yuan is stronger. The team treats CNH as the case's CNY (to confirm with the lecturer, Q22). The team's app flips a CNH/USD price automatically."));
body.push(p("**Every trade is against USD.** The platform does not trade one non-USD currency directly for another, so to go from yen to euro you sell yen for dollars and then buy euro: two tickets and two fees."));
body.push(p("Holding a currency because you expect it to rise is being **long** that currency. Selling a currency you do not hold, expecting it to fall, is being **short**. Whether the platform allows shorts is an open question for the lecturer (Q13), so the plan mostly uses longs in non-USD currencies, which is the same as being short USD."));

body.push(h2("C.2 Two prices, the spread and pips"));
body.push(...bullets([
  "Every pair shows two prices. The **ask** (offer) is the higher one: it is what you pay when you buy. The **bid** is the lower one: it is what you receive when you sell. Example: bid 1.0979, ask 1.0983.",
  "The gap between them is the **spread**. It is a cost: if you buy and sell straight away, you lose the spread. We are **price takers** (we accept the bank's prices), so we always pay it.",
  "A **pip** is the usual smallest step: 0.0001 for EUR/USD, GBP/USD, AUD/USD and USD/CNY, and 0.01 for USD/JPY. \"EUR/USD rose 50 pips\" means it rose by 0.0050.",
  "Each order also costs a **USD 10 fee** (assumed). On top of that, the price you actually get can differ slightly from the estimate on screen, because the price keeps moving while the order goes through.",
]));

body.push(h2("C.3 How profit and loss work: two worked examples"));
body.push(p(`**Example 1: buy euro.** We buy EUR ${f0(ex1.amt)} at EUR/USD ${ex1.in}. This costs USD ${f0(e1cost)}.`, { keepNext: true }));
body.push(...bullets([
  `If EUR/USD rises to ${ex1.up} (up 50 pips), the euro is worth USD ${f0(ex1.amt * ex1.up)}: a gain of USD ${f0(e1up)}. After two fees (buy and sell) the profit is USD ${f0(e1up - 20)}.`,
  `If EUR/USD falls to ${ex1.dn} (down 50 pips), the euro is worth USD ${f0(ex1.amt * ex1.dn)}: a loss of USD ${f0(-e1dn)}, or USD ${f0(-e1dn + 20)} after fees.`,
]));
body.push(p(`**Example 2: buy yen.** We buy JPY 15,000,000 when USD/JPY is ${ex2.in}. This costs USD ${f0(e2cost)}.`, { keepNext: true }));
body.push(...bullets([
  `If USD/JPY falls to ${ex2.dn} (the yen strengthens by 2 yen), the yen is worth USD ${f0(ex2.amt / ex2.dn)}: a gain of about USD ${f0(e2gain)} before fees.`,
  `If USD/JPY rises to ${ex2.up} (the yen weakens), the yen is worth USD ${f0(ex2.amt / ex2.up)}: a loss of about USD ${f0(-e2loss)}.`,
]));
body.push(p("Both examples ignore the spread. They show why one order can only gain or lose a few hundred to a few thousand dollars: the case's size limits keep every bet small against USD 5 million, which is why the marks go to the reasoning, not the profit."));

body.push(h2("C.4 Stop, target and reward to risk"));
body.push(...bullets([
  "The **stop** (stop-loss) is the price at which we admit the idea is wrong and close the trade, to keep the loss small. It is decided **before** the trade and is never moved further away.",
  "The **target** (take-profit) is the price at which we take the profit.",
  "**Reward to risk** compares the two distances: if the target is 2.00 yen away and the stop 1.00 yen away, reward to risk is 2 to 1. The plan requires at least 1.5 to 1, so a trade can be wrong more often than right and still not lose money overall.",
  "Ask the lecturer or test in practice whether the platform supports automatic stop and limit orders. If it does not, the member who placed the trade must watch the price and close it by hand, and must tell the team when they cannot watch.",
]));

body.push(h2("C.5 The chart tools in plain words"));
body.push(p("All five tools are free on TradingView: open the pair (for example USDJPY or USDCNY), add EMA, RSI and ATR from the Indicators menu, and use the Fibonacci retracement and horizontal line tools from the drawing toolbar on the left. The free plan limits how many indicators fit on one chart, so keep only the ones in this table."));
body.push(table(
  ["Tool", "What it is", "How we use it"],
  [
    ["Support and resistance", "Price areas where the market turned before. Support is a floor where buyers stepped in; resistance is a ceiling where sellers stepped in.", "We buy near support or sell near resistance, in the direction our card says."],
    ["Trend and EMA (exponential moving average)", "A line showing the average price over the last 20 or 50 periods, giving more weight to recent prices. Price above a rising line means an uptrend.", "A quick check that the chart agrees with our economic view. If it disagrees, we trade smaller or wait."],
    ["Fibonacci retracement", "After a big move, prices often come partly back before continuing. The tool draws lines at 38.2%, 50% and 61.8% of the move.", "The band between 38.2% and 61.8% is where we look to enter."],
    ["ATR (average true range)", "How far the price typically moves in one day.", "Sets how far away the stop goes, so normal daily noise does not knock us out."],
    ["RSI (relative strength index)", "A 0 to 100 gauge of how fast the price has moved. Above 70 is stretched up; below 30 is stretched down.", "Only a warning: we do not buy when it is above 70 or sell when it is below 30."],
  ],
  [2100, 3800, 3738],
));
body.push(spacer(40));
body.push(p("Chart tools describe where the price has been; they do not predict news. That is why the economic view comes first, and why we write down the stop before every trade."));
body.push(p("**How the five tools work together on one trade.** The forecast card decides which currency to buy. The tools decide only three things: where to buy, where to give up (the stop) and where to take profit (the target). Figure C.1 shows them on one buy setup.", { keepNext: true }));
body.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 60, after: 40 }, keepNext: true, children: [new ImageRun({ type: "png", data: fs.readFileSync("" + require("path").join(__dirname, "figures", "fib_setup.png") + ""), transformation: { width: 600, height: 362 } })] }));
body.push(p("Figure C.1: a buy setup. The leg runs from A to B; the price pulls back into the 38.2% to 61.8% zone, where we buy; the stop sits beyond the zone plus an ATR buffer; the target is the end of the leg. Illustrative, not market data.", { run: { size: 18, italics: true, color: "595959" } }));
body.push(...numbered([
  "**The leg (where to draw).** The last completed move in the card's direction, from its start (A) to its end (B). Rules: 10 to 40 trading days long; each turning point confirmed by at least 3 days on each side; B must be the most extreme price of the move. The app finds the leg itself; on TradingView you draw from A to B. A leg that is too short is noise.",
  "**Fibonacci retracement (where to buy).** After a strong move, prices usually come part of the way back before continuing. The band between 38.2% and 61.8% of the leg is the buy zone: buying a dip in the direction we expect. Price above the zone: Wait, do not chase. Price through the 61.8% line and still going: the move may be failing.",
  "**EMA 20 and EMA 50 (is the trend on our side?).** Smoothed averages of the last 20 and 50 days. If the 20 is on the right side of the 50 (above it when we expect the currency to rise), the trend agrees; if not, the app says enter at half size. An EMA running through the zone also counts as a second tool there.",
  "**ATR, average true range (where the stop goes).** The average daily swing over 14 days. The stop sits beyond the far edge of the zone by 0.5 ATR (1 ATR on FRED's close-only data), so a normal day's wiggle does not knock us out; only a real failure does.",
  "**RSI, relative strength index (is it stretched?).** A 0 to 100 gauge: above 70 stretched up, below 30 stretched down. Stretched in our direction before entry: Skip, the easy part has gone. Stretched after a gain on an open position: Trim.",
]));
body.push(p("**The three checks before Enter.** (1) Confluence: at least two tools agree on the zone, for example Fibonacci plus an old turning point or an EMA. (2) Reward to risk of at least 1.5: the distance to the target is at least 1.5 times the distance to the stop (1R is a gain equal to the amount risked). (3) RSI not stretched, and no scheduled release within 30 minutes."));
body.push(note([
  "**Worked example: USD/CNY practice on FRED data to 23 November.** On USD/CNY the number goes down when CNY strengthens, so Figure C.1 is upside down; the rules are the same.",
  "Zone 6.6728 to 6.6881; entry 6.6804 (middle of the zone); stop 6.6928 (beyond the zone plus 1 ATR); target 6.6480 (the end of the leg).",
  "Risk 6.6928 - 6.6804 = 0.0124; reward 6.6804 - 6.6480 = 0.0324; reward to risk 0.0324 / 0.0124 = 2.6, so the trade passes.",
  "Later the price fell to about 6.65, below the zone and near the target: buying there would have been chasing, so the verdict became Wait for a new pull-back.",
]));
body.push(p("**Their limits.** The tools do not predict anything. They are a disciplined way to choose price levels: buy on a dip, accept a small known loss, aim for a larger gain. A surprise release or a central bank intervention can jump past any level, which is why we check the calendar and keep positions small. In the report the zones are treated as an execution and risk tool and are tested against our own fills, which is the critical evaluation the marker looks for."));

body.push(h2("C.6 One complete example: a T2 yen trade (illustrative numbers)"));
body.push(...numbered([
  "**The card says:** the yen should strengthen, so we want USD/JPY to fall. We will buy yen.",
  `**Find the latest move in our direction:** suppose USD/JPY fell from ${f2(hi)} to ${f2(lo)} (a drop of ${f2(rng)} yen) and has started to bounce back up.`,
  `**Draw the zone:** on TradingView, select the Fibonacci retracement tool and drag it from the top of the drop to the bottom. The levels of that drop are 38.2% at ${f2(f382)}, 50% at ${f2(f50)} and 61.8% at ${f2(f618)}. If an earlier resistance level also sits inside ${f2(f382)} to ${f2(f618)}, two tools agree and this is our zone for buying yen.`,
  `**Set the stop:** suppose ATR is ${f2(atr)} yen. The stop goes 0.5 ATR beyond the far edge of the zone: ${f2(f618)} + ${f2(0.5 * atr)} = ${f2(stop)}. If USD/JPY rises above ${f2(stop)}, the idea is wrong and we close.`,
  `**Set the target:** the bottom of the last move, ${f2(target)}.`,
  `**Check reward to risk:** entering at ${f2(entry)}, the risk is ${f2(risk)} yen and the reward ${f2(reward)} yen, about ${(reward / risk).toFixed(1)} to 1, above the 1.5 minimum, so the trade is allowed.`,
  `**Check the money:** one ticket of JPY 15 million bought at ${f2(entry)} costs about USD ${f0(tUsdEntry)}. At the stop it would lose about USD ${f0(lossPerTicket)}; at the target it would gain about USD ${f0(gainPerTicket)} (before fees). Four tickets could lose about USD ${f0(4 * lossPerTicket)}, inside the USD 10,000 limit for the thesis.`,
  "**Place it in steps:** first ticket near the bottom edge of the zone, more only if the price moves deeper into the zone and the stop still holds.",
  "**Record it:** write the trade note, add the row to your trade-log file, save the chart screenshot, and post the trade in the team chat.",
]));

body.push(h2("C.7 Checklist before every trade"));
body.push(...numbered([
  "Which card is this from, and which direction does it say?",
  "Is a scheduled release due in the next 30 minutes? If yes, wait.",
  "Is the price inside a zone where at least two tools agree?",
  "Stop, target and size written down? Reward to risk at least 1.5 to 1? Loss at the stop within the thesis limit?",
  "Posted the pair, direction and size in the team chat, and checked Order History so nobody duplicates it?",
  "Place the order and check the fill (price and amount).",
  "Log it straight away in `trading/trade-log/<initials>.csv`, write the platform trade note, and save the screenshot.",
  "Who is watching the stop and target, and until when?",
]));

body.push(h2("C.8 Beginner mistakes to avoid"));
body.push(...bullets([
  "Getting the direction wrong on USD/JPY or USD/CNY (the yen and yuan are the **second** currency).",
  "Trading in the minutes before a big release, when prices can jump either way.",
  "Moving the stop further away because the trade is losing, or adding more to a losing trade outside the plan.",
  "Trying to win back a loss straight away with a bigger trade (revenge trading).",
  "Doing most of the trades on the last day, or placing trades just to reach 15.",
  "Very small orders, where the USD 10 fee eats most of any gain.",
  "Two members placing the same order on the shared account.",
  "Not writing the reason and the levels at the time: they cannot be reconstructed honestly later, and the report and the interview depend on them.",
]));

body.push(h2("C.9 Glossary"));
body.push(table(
  ["Term", "Meaning"],
  [
    ["Base and quote currency", "In EUR/USD, EUR is the base and USD the quote; the price is how many quote units buy one base unit"],
    ["Long and short", "Long: holding a currency expecting it to rise. Short: sold, expecting it to fall"],
    ["Bid, ask, spread", "Sell price, buy price, and the gap between them"],
    ["Pip", "Usual smallest price step: 0.0001, or 0.01 for yen pairs"],
    ["Ticket or deal", "One order on the platform, within the case's size limits"],
    ["Stop and target", "Pre-set prices to close for a loss or for a profit"],
    ["Central bank and policy rate", "The authority that sets a country's main interest rate (Fed, ECB, BoJ, PBoC, RBA, BoE)"],
    ["Basis point (bp)", "0.01 percentage point; a 25 bp hike raises a rate by 0.25 points"],
    ["CPI or HICP", "Consumer price index, the main inflation measure (HICP is the euro-area version)"],
    ["Surprise", "The difference between a result and what the market expected"],
    ["Carry trade", "Borrowing in a low-rate currency to hold a high-rate one; profitable in calm times, but can crash suddenly"],
    ["Hedging and speculation", "Hedging reduces a risk the company already has (the required purchases); speculation takes a new risk for profit (the 15 trades)"],
    ["PBoC fixing", "The reference rate for USD/CNY that China's central bank publishes each morning"],
    ["Intervention", "A government or central bank buying or selling its own currency to move the rate"],
  ],
  [2600, 7038],
));
}


// ---------- Appendix D: step-by-step guide ----------
body.push(spacer(80));
body.push(h1("Appendix D. Step-by-step guide: from view card to logged trade"));
body.push(p("Everything here is free. The tools are in the team repository's `trading/` folder (GitHub: kienducnguyen317-netizen/FMI-A3). The words in bold are the names of buttons or menus."));
body.push(h2("D.1 One-time setup (each member, about 30 minutes, before the reset)"));
body.push(...numbered([
  "**Get the repository.** Accept the GitHub invitation, then use **GitHub Desktop** (Clone repository) or the green **Code** button, **Download ZIP**. Working rules are in `docs/TEAM_SYNC.md`.",
  "**Install R and RStudio** (both free) from posit.co, then in the RStudio **Console** type `install.packages(c(\"shiny\", \"plotly\", \"DT\"))` and press Enter.",
  "**Test the app.** In RStudio open `trading/app/app.R` and click **Run App**. Pick a demo file (synthetic data, practice only) and look at the Chart and Plan tabs.",
  "**Recent prices need no setup.** The app's step 3 uses the team's free Alpha Vantage keys stored in the repository. A member who wants their own key gets one free at https://www.alphavantage.co/support/#api-key and types it in the optional key box.",
  "**Set up TradingView** (free account). Open each pair you trade (USDJPY, EURUSD, GBPUSD, AUDUSD, and USDCNY for the yuan), choose **D** (daily) at the top, and add from **Indicators**: EMA with length 20, EMA with length 50, and RSI (14). Add ATR (14) if the free plan allows; otherwise read ATR from the app. Save the layout.",
  "**Check the platform's quotes.** On StockTrak, open the order screen for each currency and write down how it is quoted (for example USD/JPY 158.4, or CNH/USD 0.1497) and which button buys the foreign currency. Put this in your card. The TradingView chart StockTrak links to for the yuan is CNH/USD, where number up means the yuan is stronger.",
  "**Create your files.** Copy `cards/_template.md` to `cards/<initials>_<PAIR>.md` and `trading/trade-log/_template.csv` to `trading/trade-log/<initials>.csv`. Write your card before the reset.",
]));
body.push(h2("FRED pages for the five pairs (free data)"));
body.push(table(
  ["Pair", "FRED series", "Quoted as", "Page (click Download, then CSV)"],
  [
    ["USD/CNY", "DEXCHUS", "Yuan per 1 US dollar", "https://fred.stlouisfed.org/series/DEXCHUS"],
    ["USD/JPY", "DEXJPUS", "Yen per 1 US dollar", "https://fred.stlouisfed.org/series/DEXJPUS"],
    ["EUR/USD", "DEXUSEU", "US dollars per 1 euro", "https://fred.stlouisfed.org/series/DEXUSEU"],
    ["GBP/USD", "DEXUSUK", "US dollars per 1 pound", "https://fred.stlouisfed.org/series/DEXUSUK"],
    ["AUD/USD", "DEXUSAL", "US dollars per 1 Australian dollar", "https://fred.stlouisfed.org/series/DEXUSAL"],
  ],
  [1200, 1500, 2700, 4238],
));
body.push(spacer(40));
body.push(p("All five are the Federal Reserve's H.10 noon buying rates in New York: one rate per day, updated weekly on Mondays. The app's FRED button downloads the same data. Because FRED is official, the same figures can be cited in the report, for example: Board of Governors of the Federal Reserve System (US), Japanese Yen to U.S. Dollar Spot Exchange Rate [DEXJPUS], retrieved from FRED, Federal Reserve Bank of St. Louis."));
body.push(h2("D.2 Before every trade (about 10 minutes)"));
body.push(...numbered([
  "**Read your card:** the direction, the level that proves it wrong, and the next scheduled events. If a release is due in the next 30 minutes, stop and wait.",
  "**Run the app**, following the sidebar's numbers: **1** choose the pair; **2** Download the pair's daily history from FRED; **3** Get the recent daily prices (Alpha Vantage), because FRED updates on Mondays with about a week's lag (the 30 November update ends on 23 November) and step 3 adds the missing days; **4** choose what your card says; **5** click **Get the current price now** (the live rate; click again just before trading, and check StockTrak's quote, which decides the fill). The banner shows the verdict and the zone, entry, stop, target and reward to risk. The **Report** tab lists every figure and has a block to copy into Claude, which explains each figure and gives the verdict and trade note.",
  "**Draw the zone on TradingView's live chart:** pick the drawing toolbar's **Fib Retracement** tool, click the start of the last clear move and then its end (for a move up: the low, then the high; for a move down: the high, then the low). Use completed swing points, never the candle still forming. The zone is between the 0.382 and 0.618 lines.",
  "**Look for a second tool inside the zone:** an earlier turning point (support or resistance) or the EMA 20 or 50 line. One tool alone is not enough.",
  "**Check the numbers** in the app's **Plan** tab, box **Check your own levels**: enter your entry, stop and target from TradingView. Go ahead only if the target is in the card's direction, reward to risk is at least 1.5, and the loss at the stop is within the USD 10,000 thesis limit.",
  "**Take the screenshot:** TradingView camera icon, saved as `data/screenshots/<initials>_<yyyymmdd_hhmm>_<pair>.png` with the time visible.",
  "**Tell the team:** post the pair, direction, size and levels in the team chat, and check **Order History** on StockTrak so nobody places the same order.",
  "**Place the order on StockTrak:** buy or sell the currency against USD (there are no cross trades), within the deal limit. Check the fill price and amount once it appears.",
  "**Record it straight away:** write the platform trade note (card, macro driver, zone, stop, target) and add a row to `trading/trade-log/<initials>.csv`. Copy the `technical_zone` text from the app's **Report** tab.",
  "**Agree who watches the stop and target,** and until when. If the platform has no automatic stop order, that person closes the trade by hand.",
  "**Save your work to GitHub:** pull `main`, commit only your own trade-log, card and screenshot (names with your initials) and push to `main`, or ask Claude to.",
]));
body.push(h2("D.3 Every day during the window"));
body.push(...bullets([
  "Review each open position in the app's **Positions** tab (type in the position, or load your trade-log file, and enter today's price). It answers Hold, Add, Trim, Take profit, Move stop to entry or Close, with the reason and the action. Every Add, Trim, Take profit and Close is a transaction: place it, write its trade note and log it. A stop is never moved further away.",
  "The data and evidence owner exports Trade Notes and Transaction history from StockTrak into `data/`.",
  "If the view changes, add a dated line to the card's change log with the reason before trading on the new view.",
]));
body.push(h2("D.4 Asking Claude to help"));
body.push(p("Each member can open a Claude session on the repository and use the bundled `fx-ta-analysis` skill. Start with: \"Read CLAUDE.md and STATUS.md. Fetch and merge origin/main first. I am member <initials>.\" Then, for example:"));
body.push(p("**Every official session, upload three things together:** the zone report block (the app's Report tab, Copy button), the TradingView screenshot of the same pair with your drawing, and your trade-log CSV (`trading/trade-log/<initials>.csv`). Claude creates that CSV, empty, at your first official run after the reset; from then on download it from your branch or keep your own copy. Claude reads your open positions from it, checks the drawing against the block, gives the verdict and trade notes, logs your trades and pushes everything to your branch."));
body.push(...bullets([
  "\"Analyse USDJPY with my card.\" Claude checks the card and calendar, runs the zone tool on FRED data, explains the result in plain words and gives a verdict.",
  "\"Check my Fibonacci drawing\" with a TradingView screenshot. Claude checks the anchors, the quote direction and whether a second tool agrees.",
  "\"Review my open positions.\" Claude compares each open trade with its stop, target and zone and gives Hold, Add, Trim, Take profit, Move stop to entry or Close, with a trade note for every action.",
]));
body.push(...bullets([
  "\"Log this trade\" with the platform confirmation (screenshot or the typed fill). Claude writes the trade-log row next to the trade note, adds it to your file once you say yes, runs the checker, and pushes your files to your branch (D.5). It gives you the pull-request link; you open it.",
]));
body.push(p("Claude never places trades and never logs a trade from memory: it records only the fill the platform shows, after you confirm the row, and only in your own file and branch. Its verdicts apply the team's rules to the data, and the decision stays with the team."));

body.push(h2("D.5 Saving and sharing your work (Git)"));
body.push(p("What to write is set out in Appendix B: a platform trade note and a trade-log row for every transaction, saying the same thing. This section covers where those files go. Your computer is only where you edit; teammates and Claude sessions see your work only after it reaches `main` on GitHub. **During trading everyone pushes straight to `main`** (decision of 2 December 2026), with four rules."));
body.push(...numbered([
  "**Pull before every change:** `git pull --rebase origin main` (GitHub Desktop: Fetch origin, Pull origin). The GitHub website always starts from the latest version.",
  "**Touch only files carrying your initials** (kn, tt, nn, pn): `trading/trade-log/<initials>.csv`, `cards/<initials>_*`, `trading/analysis/ta_log_<initials>.csv` and `<initials>_*` reports, `data/screenshots/<initials>_*`. Shared files (plans, guides, CLAUDE.md, STATUS.md) change only through the integrator.",
  "**Append only** to trade logs and change logs; never edit or delete an earlier line.",
  "**If a push is rejected, pull and push again. Never force-push.** Stage your own files by name (`git add trading/trade-log/kn.csv ...`), never `git add -A`.",
  "**Final exports:** only the data and evidence owner puts the Trade Notes and Transaction history exports in `data/exports/`, unchanged, named with the date and time.",
]));
body.push(plain([
  "Pull, edit only your own files, push to main. Everyone sees your work as soon as it is pushed.",
  "Trade logs are one file per member, so two people pushing at once never edit the same file; a rejected push only means: pull, then push again.",
]));

// ---------- document ----------
const doc = new Document({
  creator: "Team",
  title: "BAFI3182 ASM2 and ASM3: plan and timeline",
  styles: {
    default: { document: { run: { font: FONT, size: 21 } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 28, bold: true, color: NAVY },
        paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 23, bold: true, color: "2F5496" },
        paragraph: { spacing: { before: 160, after: 80 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: {
    config: [{
      reference: "numbers",
      levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 540, hanging: 300 } } } }],
    }, {
      reference: "bullets",
      levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 540, hanging: 270 } } } }],
    }],
  },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, right: 1134, bottom: 1134, left: 1134 } } },
    footers: {
      default: new Footer({
        children: [new Paragraph({
          alignment: AlignmentType.CENTER,
          children: [
            new TextRun({ text: "ASM2 and ASM3 plan and timeline, 1 December 2026 (discussion draft)   |   Page ", font: FONT, size: 16, color: "7F7F7F" }),
            new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 16, color: "7F7F7F" }),
            new TextRun({ text: " of ", font: FONT, size: 16, color: "7F7F7F" }),
            new TextRun({ children: [PageNumber.TOTAL_PAGES], font: FONT, size: 16, color: "7F7F7F" }),
          ],
        })],
      }),
    },
    children: body,
  }],
});

Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync("/home/claude/build_plan/ASM2_ASM3_team_plan.docx", buf);
  console.log("written");
});
