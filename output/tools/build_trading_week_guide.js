const fs = require("fs");
const { EVENTS, EVENT_ASK } = require("./events.js");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  AlignmentType, LevelFormat, HeadingLevel, BorderStyle, Footer, PageNumber, TableLayoutType,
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


// ---------- content: trading-week guide ----------
const body = [];
body.push(new Paragraph({ spacing: { before: 0, after: 60 }, children: [new TextRun({ text: "BAFI3182 ASM3", font: FONT, size: 20, color: "595959", bold: true })] }));
body.push(new Paragraph({ spacing: { before: 0, after: 80 }, children: [new TextRun({ text: "Trading week guide", font: FONT, size: 40, bold: true, color: NAVY })] }));
body.push(p("Practical case 5 (Corporation 5, Europe). Wednesday 2 December to **12:00 ICT on Tuesday 8 December** (lecturer's announcement): about five trading days. The short version of the team plan (`docs/ASM2_ASM3_team_plan.docx`) for use at the screen: rules, the daily workflow, the event calendar and what to ask Claude. Values marked **proposed** are the plan's proposals until the team agrees them (decisions D1 to D8). Where this guide and the plan differ, the plan and the brief win.", { run: { size: 20, color: "595959" }, after: 160 }));

// 1
body.push(h1("1. The week at a glance"));
body.push(table(
  ["When", "What we do", "Events (ICT)"],
  [
    ["Wed 2 Dec", "Reset at 8 a.m. (to confirm). First official Claude run creates each member's trade-log CSV. Start the required purchases: JPY and CNY", "PBoC fixing about 08:15"],
    ["Thu 3 Dec", "Required purchases continue. Speculative trades only in a zone", "Fixing 08:15"],
    ["Fri 4 Dec", "JPY and CNY required purchases done; EUR tickets after the jobs report. Cut or close what you do not want to hold through the release", "US jobs report 20:30"],
    ["Sat 5 to Sun 6 Dec", "Review the week: P&L by script, cards still valid? Plan Week 7", "None"],
    ["Mon 7 Dec", "Last full trading day: finish the EUR reserve; keep trading valid zones (aim for 25 or more speculative trades). Decide what stays open into Tuesday", "Fixing 08:15"],
    ["Tue 8 Dec", "Morning only: China trade (about 10:00) and the RBA (10:30), then last trades well before **12:00 ICT, when trading ends**", "China trade 10:00; RBA 10:30"],
    ["Right after the class", "Final exports of Trade Notes and Transaction history, unchanged, to `data/exports/`", "Choose the one event (D5)"],
  ],
  [1700, 5638, 2300],
));

// 2
body.push(h1("2. Rules that do not change"));
body.push(...bullets([
  "**Every trade is against USD.** There are no cross trades: EUR to JPY takes two tickets and two fees.",
  "**Buy and sell only, no shorting.** Card says the currency gets **stronger** → **Buy** it, later **Sell** it to close. Card says it gets **weaker** → no new trade; only **Sell** speculative holdings of it. Never sell the required purchases. A stronger-dollar view means staying in USD.",
  "**The platform's yuan is CNH, quoted CNH/USD** (about 0.15; a higher number means a stronger yuan). FRED's USD/CNY is onshore and only approximates it; final levels come from TradingView's CNH chart and the StockTrak quote. The tools flip CNH/USD prices automatically.",
  "**Deal limits per ticket:** CNY (CNH) 100,000 to 500,000; JPY 5 million to 15 million; EUR 10,000 to 50,000; GBP 10,000 to 50,000; AUD 10,000 to 100,000. One ticket normally uses the maximum.",
  "**Fee:** assume USD 10 per ticket each way until the lecturer confirms.",
  "**A trade note on every transaction,** including required purchases and every close, written in the platform's Trade Notes box before Place Order. The Trade Notes export is a submitted file.",
  "**As many speculative trades as the strategy supports; at least 15.** The lecturer asks for as many transactions as possible, based on our strategy and analysis, so take every valid zone entry and planned exit; aim for 25 or more across the team (five or more a day). Never place a trade the card and zone do not support only to raise the count, and do not leave trades to the last hours.",
  "**Loss limits (proposed):** USD 10,000 per idea; USD 25,000 for all speculation (then stop and review as a team). JPY exposure at most 15% of the account including the required yen; any other currency at most 10%; net USD short at most 15%.",
  "**Every trade has its stop and target written before the click.** A stop is never moved further away.",
  "**No chasing:** buy only inside the zone. No new position in the 30 minutes before a scheduled release unless the card says why.",
  "**One shared account:** post the pair, direction, size and levels in the team chat and check Order History before placing, so nobody doubles an order.",
]));

// 3
body.push(h1("3. Required purchases, case 5 (finish by Monday 7 December, proposed)"));
body.push(table(
  ["Currency", "Need", "Tickets", "When", "Tag and note"],
  [
    ["JPY (leases in Japan)", "JPY 50,000,000 (about USD 311,000)", "4 (15m, 15m, 15m, 5m)", "Wed 2 to Thu 3 Dec; USD/JPY is near 161, where Japan and the US intervened in July, and the research expects the yen to strengthen", "PRIMARY n/4 (JPY lease); reason for the timing"],
    ["CNY (supplier in China)", "CNY 1,000,000 (about USD 150,000)", "2 of CNH 500,000", "Wed 2 to Thu 3 Dec, over two fixings; the research expects the yuan to strengthen", "PRIMARY n/2 (CNY supplier); time against the 08:15 fixing"],
    ["EUR (reserve, local currency)", "At least USD 250,000: EUR 235,000 (about USD 256,000)", "5 (4 of 50,000, 1 of 35,000)", "Spread: one or two early, the rest after the US jobs report (Fri 4 Dec 20:30) and on Mon 7 Dec; the research expects EUR flat to lower", "PRIMARY n/5 (EUR reserve); check the total stays above USD 250,000"],
  ],
  [1500, 2100, 1700, 2738, 1600],
));
body.push(p("Benchmark (D3): total USD paid including fees and the average rate per currency, against buying everything at the first ask after the reset. Required purchases skip the zone check; they follow the card's timing."));

// 4
body.push(h1("4. The speculative ideas and the research verdicts (2 December)"));
body.push(p("Verdicts from the research run of 2 December (`docs/ASM3_pair_outlook_20261202.md`; evidence rows E12 to E33). The card still decides each trade, and the app's zone decides the price. Buy and sell only: a currency we expect to weaken means staying in USD."));
body.push(table(
  ["Idea", "Verdict (to Tue 8 Dec)", "Maximum", "How it is traded"],
  [
    ["T1 CNY (USD/CNY card, KN)", "Buy CNH. Medium confidence; window 6.62 to 6.68; 3 months 6.60", "2 tickets of CNH 500,000", "Required CNY first. T1 only on a pull-back into a zone redrawn on the current chart. Wrong if the fixing returns above 6.7100 for two sessions or CNH trades above 6.70"],
    ["T2 JPY", "Buy JPY, small. Low to medium confidence; window 157.0 to 162.5", "1 to 2 tickets of JPY 15m (cut from 4)", "Near 161, where the US and Japan intervened on 31 July. Wrong if USD/JPY holds above 162 for two days with no action"],
    ["T3 EUR", "Stay in USD. Medium confidence; window 1.080 to 1.098", "Required EUR reserve only (5 tickets)", "Spread the EUR reserve tickets; most after payrolls (Fri 4 Dec 20:30). Revisit a speculative EUR buy if payrolls are below about 50K or EUR/USD closes above 1.100"],
    ["T4 AUD", "Stay in USD. Medium confidence; window 0.655 to 0.668", "0 (up to 3 tickets only on a hawkish RBA)", "RBA hold priced for Tue 8 Dec 10:30 (inside the window, which ends 12:00); buy AUD only on a hawkish surprise and sell before 12:00"],
    ["GBP", "Stay in USD. Medium confidence; window 1.292 to 1.316", "0", "A BoE hike is priced more firmly than economists expect, so the surprise risk runs against GBP"],
    ["Reserve", "New idea after new information", "USD 250,000", "Released only by team agreement, recorded in the decisions log"],
  ],
  [1700, 2700, 1900, 3338],
));
body.push(p("**Trading as much as the strategy supports.** With EUR, GBP and AUD on hold, most speculative trades come from CNH and JPY: several smaller entries inside each zone, partial exits at targets, and re-entries on new pull-backs, plus any trade the payrolls result or the RBA opens. Each needs its own note. Never place a trade only to raise the count."));
body.push(table(
  ["Idea", "Direction", "Maximum", "How it is traded"],
  [
    ["T1 CNY (USD/CNY card, KN)", "CNY stronger, modestly", "2 tickets of CNH 500,000", "Only on a pull-back into the zone; the old 23 Nov zone is stale, so redraw on the current chart"],
    ["T2 JPY", "Yen stronger (USD/JPY lower)", "4 tickets of JPY 15m", "Scale in on USD/JPY strength near 160; one stop for the whole idea; take profit in steps on a sharp fall"],
    ["T3 EUR", "Modestly long EUR; trade US data surprises", "6 tickets of EUR 50,000", "Small start; add or cut after each US release by its surprise against consensus"],
    ["T4 AUD", "Only a hawkish RBA surprise (AUD up)", "3 tickets of AUD 100,000", "No position before Tue 8 Dec 10:30; buy AUD only on a hawkish surprise and sell before 12:00 ICT the same day. A dovish result: stay out"],
    ["Reserve", "New idea after new information (for example GBP)", "USD 250,000", "Released only by team agreement, recorded in the decisions log"],
  ],
  [2000, 2300, 1900, 3438],
));

// 5
body.push(h1("5. What the verdicts mean"));
body.push(table(
  ["Verdict", "Meaning", "Action"],
  [
    ["Enter", "Price inside the zone in the card's direction; at least two tools agree; reward to risk at least 1.5; RSI not stretched", "Place one ticket, note, log"],
    ["Wait", "Right direction, but price is outside the zone", "Do nothing; Claude gives a one-line watch level"],
    ["Skip / Stay out", "Card invalid, RSI above 70 or below 30, or a release within 30 minutes", "Do nothing"],
    ["No new trade (buy only)", "The card says the currency gets weaker: we cannot short", "Sell speculative holdings of it (inside the zone if possible); never the required purchases"],
    ["Close", "Card invalid or opposite, or the stop is hit", "Close all of it"],
    ["Take profit", "Target hit", "Close half; stop to entry"],
    ["Trim", "Up at least 1R and RSI stretched", "Close a third; stop to entry"],
    ["Move stop", "Up at least 1R", "Stop to entry (never further away)"],
    ["Add", "Back in the zone with confluence, within the loss limit and fewer than 4 tickets", "One more ticket"],
    ["Hold", "None of the above", "Nothing"],
  ],
  [1500, 5338, 2800],
));
body.push(p("For open positions the first matching row wins, from Close downwards. Every Close, Take profit, Trim and Add is a transaction: note, log and push it."));

// 6
body.push(h1("6. Step by step, every trading day"));
body.push(h2("Morning (before 08:30)"));
body.push(...numbered([
  "**Get everyone's latest work.** We all push straight to `main` during trading. GitHub Desktop: **Current branch** = `main`, then **Fetch origin** and **Pull origin**. Terminal: `git checkout main` then `git pull --rebase origin main`. Website: nothing to do, it always shows the latest `main`. A Claude session does this itself when you include the GitHub link.",
  "**Check the trade log is current:** your `trading/trade-log/<initials>.csv` should end with yesterday's last trade. Run `python3 output/tools/tradelog_check.py` (or ask Claude to) and read the summary: required purchases still missing, speculative count so far, any errors.",
  "**Check the PBoC fixing (about 08:15)** against the estimate: a fixing much weaker than expected is a warning for CNH; a stronger one supports it. Note it in the team chat.",
  "**Check today's events** in section 8 (and the day's consensus on investing.com's calendar). If a release is due within 30 minutes, no new entries until it is out.",
  "**Check the news since yesterday** for each currency you hold or plan to trade (central bank comments, Japanese intervention warnings, US-China headlines). If a forecast no longer holds, add a dated line to the card's change log first.",
  "**Review open positions** (see \"Reviewing open positions\" below) and place any exits the verdicts call for before new entries.",
  "**Agree today's plan in the team chat:** who trades which pair, which required purchases are due today (section 3), and who watches each open stop and target, until when.",
]));
body.push(h2("Before each trade (about 10 minutes)"));
body.push(...numbered([
  "Read your card: direction, the level that proves it wrong, the next event.",
  "Run the app (`trading/app/app.R`): follow the sidebar's numbers: **1** pair, **2** Download from FRED, **3** Get the recent daily prices (Alpha Vantage fills FRED's one-week gap; team keys, no setup), **4** the card's direction, **5** Get the current price now (click again just before trading; StockTrak's quote decides the fill). Copy the block from the Report tab.",
  "Draw the Fibonacci retracement on TradingView's live chart from the start to the end of the last completed move; the zone is 0.382 to 0.618. Look for a second tool in the zone (an old turning point or EMA 20/50). Take a screenshot (camera icon).",
  "Upload the block, the screenshot and your trade-log CSV to Claude (section 7) and read the verdict. Go ahead only on **Enter** (or a required purchase).",
  "Post the trade in the team chat and check Order History.",
  "Place the order on StockTrak against USD, within the deal limit, with the trade note pasted in the Trade Notes box. Check the fill.",
]));
body.push(h2("Straight after each trade"));
body.push(...numbered([
  "Tell Claude: \"Log this trade\" with the confirmation screenshot or the fill (time, side, amount, price, USD value, fee, order number). Check the row it shows and say yes.",
  "Claude runs the log checker and pushes your own files straight to `main`, then shows the commit. Check your row appears in `trading/trade-log/<initials>.csv` on GitHub.",
  "Agree who watches the stop and target, and until when. If the platform has no stop order, that person closes it by hand.",
]));
body.push(h2("Reviewing open positions"));
body.push(p("**When:** every morning after the 08:15 fixing; within 15 minutes after any release a position was held through (US jobs Fri 4 Dec 20:30; China trade about 10:00 and the RBA 10:30 on Tue 8 Dec); whenever the price nears a stop or a target; and a **final review by 11:00 on Tue 8 Dec**, so every exit is placed well before trading ends at 12:00."));
body.push(...numbered([
  "In the app, for each pair you hold: steps 1 to 4 as before, then **5 Get the current price now**. Open the **Positions** tab and enter each open position from your trade log: entry, stop, target and tickets. Tick **card still valid** only if the forecast has not changed, and **stop already at entry** if it has been moved. Copy the block from the Report tab (it now includes the position figures).",
  "Send Claude the prompt in section 7 (GitHub link, the skill line, the Report block for each pair held, the forecast with any news since). Claude reads your open positions from your trade log on `main`.",
  "Act on the verdict for each position. The first rule that matches wins: **Close** (stop reached or forecast no longer valid), **Take profit** (target reached: sell half, stop to entry), **Trim** (at least 1R up and RSI stretched: sell a third, stop to entry), **Move stop to entry** (at least 1R up), **Add** (back in the zone with confluence, within the loss limit: one ticket), or **Hold**.",
  "Every Close, Take profit, Trim and Add is a transaction: place it on StockTrak with its trade note (`closes SPEC n` or `adds to SPEC n`), then \"Log this trade\" as above. A stop is never moved further away, and required (PRIMARY) holdings are never sold.",
]));
body.push(h2("End of day (after your last trade, and before 23:00)"));
body.push(...numbered([
  "**Close out the day's records.** Every transaction placed today has a trade note on StockTrak and a row in your trade log. Ask Claude \"Run the log checker\" (or run `python3 output/tools/tradelog_check.py`) and fix any error with the next row, never by editing an old one.",
  "**Review open positions once more** if anything is held overnight, and write down in the team chat each position's stop, target and who checks it first tomorrow (Friday night: who watches payrolls at 20:30).",
  "**Update the cards.** If a view changed today, add a dated line to the card's change log with the reason and the source. Never edit an earlier line.",
  "**Save your files** (trade log, screenshots in `data/screenshots/`, Report blocks in `trading/analysis/ta/`), straight to `main`: ask Claude \"Push my files to main\", or in GitHub Desktop pull first, tick only your own files (names with your initials), write a message such as `kn: trades 2 Dec`, **Commit to main**, then **Push origin**. If GitHub rejects the push, **Pull origin** and push again; never force-push. Check on GitHub that your commit is there.",
  "**Data owner:** export Trade Notes and Transaction history from StockTrak (My Portfolio, Export To Excel) as a backup, rename them with the date and time (for example `TradeNotes_20261202_2200.xlsx`), and put them in `data/exports/` unchanged. The final exports after 12:00 on Tue 8 Dec are the ones submitted.",
  "**Tomorrow's plan in one line** in the team chat: the required purchases left, the events, and which zones each member is watching.",
]));

body.push(h2("Doing the Git steps on the GitHub website (no install)"));
body.push(p("Everything above can be done at `github.com/kienducnguyen317-netizen/FMI-A3` in a browser. During trading everyone works on **`main`** (check the branch menu, top left of the file list, says `main`) and changes only files whose names carry their own initials (kn, tt, nn, pn)."));
body.push(table(
  ["Step", "On the GitHub website"],
  [
    ["Get everyone's latest work", "Nothing to do: the website always shows the latest `main`. Reload the page."],
    ["Upload files (screenshots, Report blocks)", "Open the folder (for example `data/screenshots/`), **Add file, Upload files**, drag in files named with your initials, write a message such as `kn: screenshots 2 Dec`, keep **Commit directly to the `main` branch**, **Commit changes**."],
    ["Add a row to your trade log", "Better through Claude (\"Log this trade\"). By hand: open `trading/trade-log/<initials>.csv`, click the **pencil**, add the new row at the **end** only, **Commit changes**. Never change an earlier row or another member's file."],
    ["Add a line to a card's change log", "Open `cards/<initials>_<PAIR>.md`, pencil, add the dated line at the end of the change-log table, **Commit changes**."],
    ["If GitHub says the file changed while you edited", "Copy your new lines, reload the file, edit again from the latest version, commit."],
    ["Check what changed", "**Commits** (clock icon above the file list), or open a file and click **History**."],
    ["Download the latest version (app users without Git)", "**Code, Download ZIP**, unzip to a new folder; copy your own files out of the old folder first."],
  ],
  [2600, 7038],
));
body.push(p("The website cannot run the app or the log checker. Run those on your computer, or ask Claude in a session."));

// 7
body.push(h1("7. Working with Claude"));
body.push(p("**Prompt for Claude** (copy, fill in, send as one message):"));
body.push(note([
  "1. GitHub link (https://github.com/kienducnguyen317-netizen/FMI-A3/tree/main)",
  "2. \u201cSkill: /fx-ta-analysis; I am <initials> (kn/tt/nn/pn); review my open positions (if available); fetch, edit and push files named with my initials only (kn/tt/nn/pn), straight to main\u201d",
  "3. Copy block for Claude (from the app's Report tab, one per pair)",
  "4. Forecast card (pair notes pasted as text, eg: EUR/USD: stay in USD \u2026; Claude cannot open the Google Doc)",
  "5. TradingView Fibonacci screenshot",
  "6. Buy purpose (Buy for reserve / hedge / speculate)",
]));
body.push(p("7. Go ahead only on **Enter** (or a required purchase)."));
body.push(p("**After the fill** (same chat, one message):"));
body.push(note([
  "1. \u201cLog this trade\u201d",
  "2. StockTrak confirmation screenshot, or the fill: time, side, amount, price, USD value, fee, order number",
  "3. Trade note as pasted in StockTrak",
  "4. Check the row Claude shows and reply \u201cyes\u201d",
]));
body.push(p("**Reviewing the forecast** (every morning, after each release such as payrolls or the RBA, or when news hits a pair):"));
body.push(note([
  "1. GitHub link (https://github.com/kienducnguyen317-netizen/FMI-A3/tree/main)",
  "2. \u201cSkill: /fx-ta-analysis; I am <initials> (kn/tt/nn/pn); review my forecast for <pair>: check its drivers and triggers against the news below and the team outlook; say Holds / Weakened / Invalidated; if it changed and I agree, add a dated line to my card\u2019s change log; push files named with my initials only (kn/tt/nn/pn), straight to main\u201d",
  "3. Forecast card (pair notes pasted as text)",
  "4. What happened since: news headlines, the release result against consensus (eg: payrolls +60K vs +90K expected), the morning fixing for CNY",
  "5. Copy block for Claude (with the current price), if you want the zone rechecked too",
]));
body.push(p("If the forecast is **Invalidated**, make no new trades in its direction and review open positions in that pair next. Required purchases are never sold."));
body.push(p("**Reviewing open positions only** (no new trade):"));
body.push(note([
  "1. GitHub link (https://github.com/kienducnguyen317-netizen/FMI-A3/tree/main)",
  "2. \u201cSkill: /fx-ta-analysis; I am <initials> (kn/tt/nn/pn); review my open positions; fetch, edit and push files named with my initials only (kn/tt/nn/pn), straight to main\u201d",
  "3. Copy block for Claude for each pair I hold (with the Positions tab filled in)",
  "4. Forecast card (pair notes as text) and any news since",
]));
body.push(table(
  ["You want", "Say"],
  [
    ["A verdict and trade notes", "\"Here are my block, screenshot and CSV. Verdict for <pair> and my open positions.\""],
    ["To check a drawing", "\"Check my Fibonacci drawing.\" (screenshot)"],
    ["A position review", "\"Review my open positions with today's prices <prices>.\""],
    ["To log a trade", "\"Log this trade.\" (confirmation screenshot or the fill)"],
    ["To save your work", "\"Push my work.\""],
    ["An event check", "The prompts in section 8, the day before and after each event"],
  ],
  [2600, 7038],
));
body.push(p("Claude never places trades and never logs from memory: it records only the platform's fill, after you confirm the row, in your own file, pushed to `main`. Its verdicts apply the team's rules; the decision stays with you."));

// 8
body.push(h1("8. Event calendar"));
body.push(p("Check the consensus and market pricing the day before each event; the expected column was gathered on 2 December. Write the actual against the expected straight after each release, with a screenshot of the price at that time: this is the evidence for the event we analyse (D5). Trading ends at 12:00 ICT on Tue 8 Dec, so the US jobs report, China's trade data and the RBA decision (both on the morning of 8 Dec) and unscheduled events can be the analysed event. The FOMC and CPI come after; they matter only as what the market was positioning for."));
body.push(table(["Event", "When (ICT)", "In our window?", "Expected (as at 2 Dec)", "What would surprise"], EVENTS, [1750, 1250, 1250, 2700, 2688]));
body.push(spacer(60));
body.push(p("**Unscheduled risks, any day:** Japanese intervention near USD/JPY 160 (warnings three times in 2026, joint US and Japan intervention in the summer; no position against the yen near 160 without a stop); China's Politburo meeting and Central Economic Work Conference (early to mid December, dates not announced) and China's November trade and CPI data (dates to check)."));
body.push(table(["Event", "Official page (and where to see the expectation)", "Ask Claude the day before", "Ask Claude after the result"], EVENT_ASK, [1500, 2700, 2719, 2719]));

// 9
body.push(h1("9. Trade note formats"));
body.push(p("Paste into the platform's Trade Notes box before Place Order. Claude writes it with the verdict; the trade-log row says the same."));
body.push(note([
  "**Speculative entry (four lines):**",
  "`BUY CNH 500,000 vs USD | 2026-12-03 10:15 ICT | fill 0.14920`",
  "`Why: KN-USDCNY-v1: CNY expected to strengthen (managed appreciation)`",
  "`Entry: pull-back into 0.14903-0.14945 (Fibonacci + EMA50)`",
  "`Stop 0.14888 | Target 0.15013 | Reward to risk 2.5 | Risk about USD 160`",
]));
body.push(spacer(60));
body.push(note([
  "**Required purchase:** `PRIMARY 1/2 (CNY supplier) | BUY CNH 500,000 vs USD | <date, time> | fill <rate>` and one line: `Reason for timing: card expects CNY strength, so buying early fixes the USD cost`",
  "**Exit:** which trade it closes (`closes SPEC n`), tickets, fill, P&L shown by the platform, the reason (target, stop, card changed, RSI stretched, event risk) and the new stop on anything left.",
]));
body.push(spacer(60));
body.push(p("Example levels are illustrative. Fill and time always come from the platform."));

// 10
body.push(h1("10. When trading ends"));
body.push(...numbered([
  "Last trades well before 12:00 ICT on Tue 8 Dec, when trading ends: heavy traffic can block orders.",
  "Check with the log checker: required purchases complete (EUR reserve of at least USD 250,000, CNY 1,000,000, JPY 50,000,000), at least 15 speculative trades and as many more as the strategy supported, every transaction noted.",
  "Open speculative positions: close anything we do not want valued at the end price (whether positions must be closed is lecturer question Q1).",
  "Data owner exports Trade Notes and Transaction history, unchanged, to `data/exports/` and pushes them. A missing export costs 20% of the total score.",
  "Everyone: last trade-log rows and screenshots pushed to main and visible on GitHub.",
]));
body.push(h2("Still open with the lecturer"));
body.push(...bullets([
  "Q1: must positions be closed at the end? Q16: do closing orders and required purchases count towards the 15? Fee: is it USD 10 per ticket? Q22: is CNH accepted for the CNY task?",
]));
// ---------- document ----------
const doc = new Document({
  creator: "Team",
  title: "BAFI3182 ASM3: trading week guide",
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
            new TextRun({ text: "ASM3 trading week guide, 2 December 2026   |   Page ", font: FONT, size: 16, color: "7F7F7F" }),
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
  fs.writeFileSync("/home/claude/build_plan/ASM3_trading_week_guide.docx", buf);
  console.log("written");
});
