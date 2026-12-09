# Regatta brand guidelines

**Version 2.2 — 8 Dec 2026. Owner: Daniela Morales. Do not edit. Propose changes on the task board.** In force since 8 Dec 2026 (Daniela's OK in chat, 09:17 Caracas). It replaces v2.1 (in force 1 Dec 2026).

This file is a full copy of the master (project doc `claude/brand-guidelines.md`, section 16). If they differ, the master wins and the owner is told.

Sole owner (D10). Only the owner changes this guide. Everyone else reads it and proposes changes (section 14).
Applies to the app (app.regatta.tech, repo `regatta-app/regatta`) and the website (regatta.tech, repo `regatta-app/regatta-website`).

This is the single source for how Regatta looks. Every visual change, by any person or Claude session, stays inside it. If a change needs something that is not here, stop and propose it (section 14). Do not invent a value "close enough".

Status words:
- **Use** — the value for all new work.
- **Legacy** — exists in the code today. Do not copy it into new work. It changes only through a clean-up proposal.
- **Exception** — allowed only where written.
- **Open** — waits for a ruling. Marked ⚑ with the decision number.

Rulings already given by Daniela (in the decision artifacts and in chat) are written in as rules and marked (Dn, Bn, Xn, Cn, Tn, Fn, In, Ln, En, Wn, Kn, Pn…). They are in force with this version.

Full review complete (25–30 Nov), one section at a time: 1 Components ✔ · 2 Colour ✔ · 3 Type ✔ · 4 Shape and spacing ✔ · 5 Icons ✔ · 6 Logo and app icons ✔ · 7 Exports ✔ · 8 Web and images ✔ · 9 Copy style ✔ · 10 Process ✔.

---

## 1. Logo

Review 6 (Logo and app icons) ruled by Daniela on 27 Nov 2026: L1 in chat; L2–L7 and the guide-set items D1–D8 in the decision artifact, with before/after captures (artifact https://claude.ai/artifact/5o7NLkpz4dQbsCZWyJWoXZ; audit: project doc `claude/logo-icons-audit-2026-11-27.md`). Logo section closed.

- **The mark** is three sails: gold `#CAA229`, orange `#F05910`, navy `#0D3769`. Always these three. Source: `app/brand/mark.svg`. Every copy uses its exact drawing. Legacy: the idle card's own copy (agent.js IDLE_SAILS) has a shifted navy sail; it moves to the standard drawing (I17).
- **Forbidden, everywhere:** a white, off-white or cream sail (Daniela, 19 Nov 2026). Also in dark mode, loaders, icons and backgrounds. No white circle behind the mark. Never recolour it. Never suggest a light sail as a fix. Legacy: the website's home-screen icon (`apple-touch-icon.png`) has a near-white sail on navy; replaced by the cream icon (section 8).
- **Background:** cream or another light background. In dark mode the mark stays as it is, even if the navy sail is faint. App icons sit on a cream square (section 8).
- **The navy sail is always navy `#0D3769`. It never changes**, in any theme or place (L1, Daniela in chat, 27 Nov 2026). Legacy: the app's dark theme rewrites `#0D3769` inside SVGs (theme.css:33-37); removed in a clean-up (no pixel changes: checked in review 6).
- **Wordmark:** REGATTA is live text in Playfair Display SC, letter-spacing .06em. Same in app and website (T5), admin pages included. Legacy: admin and account pages .14em (server.py); website header and footer .14em, demo .12em.
- **Exception — exports (D1):** in PowerPoint, Excel, Word and PDF the wordmark is a transparent navy picture, because the reader's computer may not have the font. Excel too (T8). Checked in review 7: picture today in the Quiet deck, Word and PDF. Legacy: Excel writes REGATTA as a text cell in `#A93C0A` under the mark (export.py:4322; also rag/connector/regatta_docs.py:165); the internal designs "Regatta (mark)" and "Regatta (shell)" have REGATTA as live Playfair text (make_templates.py:157-159); chart pictures draw a small REGATTA in signal (regatta_charts.py:166, regatta_docs.py:933), which becomes navy. Where the mark sits in each export: section 4.4 (E2–E5).
- **Sizes in use (L2):** App — Home 92×66 (69×49 on phones), rail and admin pages 30×22, sign-in 69×49 (61×44 below 380 px, Exception N30, section 5), idle card 40×29, loader 50 / 20 / 14 (section 7). Website — header mark 35×25 (30×22 on phones), 16 from the mark to REGATTA, 13 above and below the lockup (W3; N13); Thanks and 404 pages 72 (56 on phones). Every website mark uses the standard drawing of `mark.svg` (viewBox 0 0 815 589) (W4). The website demo's marks follow the demo and are set when it is redone (C7). 46×33 is retired (it was never rendered). Wordmark sizes: section 3. Export sizes: section 4.4. A new size needs the owner's OK.
- **Retired (D5, E6):** the PowerPoint designs "Regatta (shell)" (wrong sail colours `#D9802A`, `#F3A95D`), "Regatta (mark)" and "Generic" are removed from the app; Quiet is the only built-in design (section 4.4). They are still selectable today (deck.py, agent.js), Legacy until the clean-up. The unused `.rg-think.on-dark` rule (cream sail) is removed in a clean-up (I17).

## 2. Typefaces

| Role | App | Website | Exports (D1) |
|---|---|---|---|
| Headings | Tenor Sans 400 | Tenor Sans 400 | Tenor Sans (Word, Excel, PDF); Arial in decks |
| Text and interface | Open Sans | Inter | Arial |
| Wordmark REGATTA | Playfair Display SC | Playfair Display SC | picture |
| Large numbers (odds, scores, key figures) (T1; D7 changed, was Playfair) | Tenor Sans 36 px | Tenor Sans 44 px, 32 on phones (N12) | — |

- Playfair Display SC is for the wordmark only (T1). It draws old-style figures, which look wrong beside text.
- Fonts are self-hosted. No Google Fonts or other outside links. The website preloads Inter 400 and Playfair as well as Tenor (T8).
- No other typeface. In the app, always through `--fh`, `--fb`, `--fm`. The sign-in and admin pages use the same three variables: their raw font names and the system and Georgia fallback names are dropped (T8).
- No monospace face in the brand. App help and permission text that shows code is Open Sans 13 px (T8). In exports, code is Arial (Legacy: Word inline code in Courier New, export.py:3151).
- Do not ship unused font files: Open Sans Italic, Playfair Bold, and Open Sans Bold (no 700 any more, T6, T8).
- Exports: Office and PDF have no 600 weight; bold there is the face's bold (review 7).
- Symbols never rely on a fallback font: see section 7.

## 3. Type scale

Only these sizes, in px, no decimals. No new size without the owner's OK. Review 3 (Type) ruled by Daniela on 26 Nov 2026: T1–T8, with before/after captures (artifact https://claude.ai/artifact/BeutKJ12d81tPMqb2f216x; audit: project doc `claude/type-audit-2026-11-25.md`).

**App — 11 steps**

| px | Use |
|---|---|
| 11 | Labels, citation marks |
| 12 | Meta, small notes |
| 13 | Secondary interface, note marks, code text |
| 14 | Interface |
| 15 | Body; counts in the sidebar (T3) |
| 17 | Lead; names in lists (calendar, search) (T3) |
| 19 | Small heading, dialog title, centre-view title; Home ask box on a computer (T4) |
| 22 | Heading |
| 26 | Section heading; asset record title (T2) |
| 36 | Page title; big numbers (T1) |
| 44 | Display |
| 54, 72 | Wordmark only |

- **Big numbers (T1):** odds on asset cards, the figure on the record, key figures. Tenor Sans 36 px, line height 1.1. Today 40, 44 and 34 (Legacy).
- **Asset record title (T2):** 26 px, line height 1.3. Legacy 30 (28 when narrow, `!important`).
- **Home ask box (T4):** 19 px on a computer, 17 on phones. The Ask button has no letter-spacing.
- **Wordmark sizes in use (T8; N24):** Home 72 (54 on phones), sign-in 54 / 48 / 36, rail 17, admin pages 15.
- **Legacy in the app (D6a, set by T1–T4, T8):** 10 → 11; 13.5 → 14; 16 → 17 for Tenor names in lists, 15 for counts and glyphs; 18 and 20 → 19 (centre-view title, dialog titles, ask box on a computer); 28, 30, 32 → 26 (record titles; admin h1 28 → 26); 34, 40, 44 on big numbers → 36; citation and note marks (.68em, .92em) → 11 and 13; 48 stays as a wordmark size. Done as one clean-up proposal, with before/after captures.

**Website — 8 steps** (approved by Daniela, 25 Nov 2026)

| px | Use | Phone |
|---|---|---|
| 13 | Caption | 13 |
| 15 | Small | 15 |
| 17 | Body | 17 |
| 20 | Lead | 20 |
| 28 | Sub-heading, quote, section headings of the privacy page (N11) | 24 |
| 44 | Every section title; big figures (N12) | 32 |
| 64 | 404 and Thanks title | 40 |
| 83 | Home hero title (variable `--fs-hero-home`, PR #43 in `regatta-website`) | 40 |

- **Website wordmark REGATTA (N13):** 20 px in the header (17 on phones), 20 in the footer (on phones too).

At the type audit (25 Nov, website `main` @ 0767444, before PR #43) the website followed the 7-step scale with no off-scale size. The demo block text renders at about 6 px on phones because the demo is scaled; it is fixed when the demo is redone (C7).

**Exports (pt) (D1):** minimums — decks 14 body, 11 tables; Word and PDF 11 body, 9 tables. Chart text may use half points (8.5, 9.5, 10.5), but never prints below 9 pt in Word and PDF (charts are scaled to the text width there).
- PowerPoint tables, the trials table included, never go below 11 pt: the table splits over more slides and the date and number columns are widened so nothing breaks mid-word (T7). Checked in review 7: the answer deck's trials table is 14/12 by default and splits by rows and columns. Legacy: the book deck (CLI, book_export.py:276) goes from 9 to 5 pt and breaks words; its cover lines are 12 pt and its cover subtitle is invisible (navy on navy, book_export.py:346-347). Citation marks in deck table cells 9–10 pt (export.py:4728, 4732) → 11.
- Word header, footer and chart text at least 9 pt. Word headings 24 / 15 / 13 / 12, no decimals outside charts (T8). Legacy: header, footer and native chart text 8 pt (export.py:2566-2567, 2981); Heading 2 12.5, Heading 3 11.5 (export.py:2551).
- PDF table text in whole points (10 or 9). Legacy: steps of 0.5 pt (export.py:2156, 2174).
- Deck footer 11 pt.
- Internal deck designs use Arial body, like the default design (T8). Since E6 only Quiet remains.
- Export line spacing stays as built: PDF 1.5, Word 1.2, decks 1.2 (T8).

**Weights (T6):** 400 and 600 only, in both products. 700 is retired: figures in answers and plain bold words (outcomes, `<strong>`, `<b>`) are 600. Legacy: 700 in `.ans .fig`, `.ctlpop .fgl`, and the browser's default bold on plain tags.
**Line height:** 1.6 text (T6, T8), 1.3 headings, 1.1 display and big numbers; 1 only for the wordmark. Legacy: 1.62 on body text and 1.2–1.55 in many places.
**Letter-spacing (T4, T5, T8):** .06em wordmark (app, website demo included, admin pages, export wordmark pictures) and uppercase labels; .1em small uppercase eyebrows (sidebar group heads, menu heads, vertical label, which are .09em today); .14em only spaced uppercase tags. Nothing else: .04, .02, .01 and the website hero's -.01em are Legacy. Wordmark on the website header, footer and demo is .06em (today .14 / .12). Legacy: the Word and PDF lockup picture has no tracking (export.py:3068).
**Numbers (T1, T6, T8):** tabular figures in tables, charts, sidebar counts, calendar and search figures, dates, and the answer tables. Big display numbers in Tenor Sans are exempt: the face has no tabular figures. Exports: Arial digits are tabular by default; no builder sets tabular figures today (check in the clean-up).

## 4. Colour

Review 2 (Colour) ruled by Daniela on 25 Nov 2026: C1–C8, with before/after captures (artifact https://claude.ai/artifact/HV6dMHkvbfbVK4LjTAGqLj).

### 4.1 Brand

| Name | Value | Use |
|---|---|---|
| Navy | `#0D3769` | Text, buttons, logo sail |
| Cream | `#F5EEE3` | Page background (light) |
| Gold | `#CAA229` | Highlights, accent bars, logo sail, alert marks in dark mode |
| Orange | `#F05910` | Logo, chart highlight, "hot" marker; risk labels and risk figures in the app's dark mode (N23) |

**Orange never** goes on hover, focus, pressed or selected states, on lines, borders, bars or icons. This holds in dark mode and in exports too (D2, C1, C2, C3). Allowed: the mark's orange sail; one highlighted value or dot in a chart (E1); the website exceptions in 4.3; risk labels and risk figures in the app's dark mode (N23).

### 4.2 App — light and dark

| Variable | Use | Light | Dark |
|---|---|---|---|
| `--bg` | Page | `#F5EEE3` | `#01060F` |
| `--surface` | Panels | cream/navy tint | `#030F22` |
| `--raise` | Raised areas, hover, cited-row tint | navy 6 % | `#061A33` |
| `--pop` | Menus, popovers, dialogs (dark) (X1) | white/cream | `#0A2340` |
| `--ink` | Text | `#0D3769` | `#F5EEE3` |
| `--ink2` | Secondary text | navy 74 % | cream 74 % |
| `--rule` / `--hair` | Lines (C4) | navy 26 % / 15 % | cream 18 % / 11 % |
| `--accent` | Accent bars, highlights | `#CAA229` | `#CAA229` |
| `--hl` | Selected (C6) | navy `#0D3769` | gold `#CAA229` |
| `--sig` | Alert marks: error bars, dots, lines, chips, flags, focus on alerts | `#A93C0A` | gold `#CAA229` (D2, C1) |
| Alert text | Error and alert text | `--sig` `#A93C0A` | `--ink` cream (C1) |
| Risk text | Risk labels and risk figures: asset card, calendar, search, sidebar, record, outcome (N23) | `--sig` `#A93C0A` | orange `#F05910` |
| `--ok` | Success | `#2E8B57` — dot, bar or icon only, never as text; the words beside it in `--ink` (C5) | `#4FB37E` |
| `--warn` | Warning ("queue full") (D3) | `#A93C0A` (must be defined; today it falls back to retired `#9A5B00`) | `#CAA229` |
| Gauge ramp | Gauges only | `#C75549` `#D98C6E` `#E8B7A0` `#F0D2C2` | same |
| Navy tints | Lines, raised areas | see 4.2a | cream tints |
| Steel | Secondary marks in dark | — | `#5D7590` |

- **Accent bars (C2):** document cards, cited rows and paragraphs, and the "What changed" box use a 3 px gold `--accent` bar, with `--raise` as the tint. A card for an empty or failed file keeps its `--sig` bar. The document preview stays light in dark mode (D51), so its cited rows follow the light values.
- **Dark mode (C1):** `--sig`, `--sig-deep` and `--warn` are gold. Legacy: dark `--sig` orange `#F05910` (via `--dk-orange`), `--sig-deep` `#F47A3D`, `--warn` `#E0B84A`. Light `--sig-deep` `#7F2D07` is the hover of the Danger button (6.1, N28).
- Source: dark tokens in `app/theme.css`; light tokens in `ask-prototype/shell-build/shell-mock.css`. `server.py` keeps a copy (`PAGE_DARK_TOKENS`), kept equal by two tests. Change both copies and both tests together.
- White `#FFFFFF` only as text on a filled navy or signal button.

### 4.2a Tints (C8)

Every see-through colour has a name. No hand-mixed tint in new work.

| Name | Light | Dark | Use |
|---|---|---|---|
| `--raise` | navy 6 % | `#061A33` | Raised areas, hover, cited rows |
| `--track` | navy 9 % | cream 7 % | Tracks, quiet fills |
| `--sig-tint` | signal 12 % `rgba(169,60,10,.12)` | gold 12 % `rgba(202,162,41,.12)` | Tint of a sentence with no source (N10) |
| `--zebra` | navy 3 % `rgba(13,55,105,.03)` | cream 3 % `rgba(245,238,227,.03)` | Zebra rows in tables (N28). New name: the code has no `--zebra` yet; the values are typed by hand (Legacy below) |
| `--hair` / `--rule` | navy 15 % / 26 % | cream 11 % / 18 % | Lines |
| `--field` | navy 55 % (N29) | steel `#5D7590` | Field underline |
| Veils | soft navy .55, deep navy .86 | black .55 / .80 | Behind dialogs (6.11) |
| `--shadow` | navy 20 % | black 60 % | Shadows only (5) |

Legacy (hand-mixed today): orange .12, gold .22, navy .03–.16 outside the list, black .45–.80 outside the veils. Each one moves to a name above, or gets a new name with the owner's OK, in one clean-up proposal with captures. Signal .12 is now `--sig-tint`. Legacy: `--sig-tint` is not in the code yet; the tint of a sentence with no source is hand-mixed signal .12 in light and dark (live.css:108). Dark `--track` is `#030F22` (`--dk-surface`) today (theme.css:27). The zebra rows are typed by hand: navy .03 light (agent.css:94), cream .03 dark (theme.css:41). Light `--field` is navy 40 % in the code (theme.css:13; server.py:7742) until the app PR that moves it to 55 %.

### 4.3 Website

| Name | Value | Use |
|---|---|---|
| Deep navy | `#071833` | Hero and deep sections, footer (Austin's ruling) |
| Cream | `#F5EEE3` | Top bar and cream sections |
| Light text | `#F3F6FB` | Text on dark |
| Grey text | `#4E5A6B` | Secondary text on light |
| Line | `#C3CFDF` | Thin lines |
| Muted | `#8397B3` | Quiet text, placeholders |

- **Where Grey and Muted go (N5–N7):** bullets of the privacy lists: Grey. The privacy note under the form button: Muted. The border of the chart switch: Grey (6.08:1).
- **Sections (C7), as built today:** home — top bar cream; hero film over deep navy; sections 2, 3 and 5 cream; sections 4 and 6 deep navy; footer deep navy. Privacy: cream with the navy footer. Thanks and 404: one cream screen each; the page background behind them, seen when the page bounces, is cream too (N19). A new section uses one of these two backgrounds; a change to the pattern needs the owner's OK.
- The top bar is cream on the navy site, so the three-colour mark shows (S5).
- **Orange on the website (C7):** the demo block keeps its orange as an Exception (demo only); Daniela plans to redo the demo later so it follows the guide. The section 2 dot chart's orange counts as a chart highlight (allowed by 4.1).
- **Website tints (X1; N8):** only these named tints, each a see-through value of a palette colour, for shades, shadows and quiet borders. Deep navy `rgba(7,24,51,a)`: `--deep-82`, `--deep-55`, `--deep-45`, `--deep-40`, `--deep-24`, `--deep-20`, `--deep-10`, `--deep-3`, `--deep-0` (a = .82, .55, .45, .4, .24, .2, .1, .03, 0). Light `rgba(243,246,251,a)`: `--light-45`, `--light-40`. Navy `rgba(13,55,105,a)`: `--navy-12`, `--navy-35`. Uses today: hero shade (`--deep-82`, `-55`, `-40`, `-10`, `-0`, and `-24`, `-20`, `-3` on phones); hero title shadow (`--deep-45`); hero arrow shadow (`--deep-55`); border of the light buttons on the hero (`--light-45`); field underline on navy (`--light-40`); demo card ring and shadow (`--navy-12`, `--navy-35`). Legacy until the clean-up: `--deep-12` (becomes `--deep-10`) and `--light-90` (unused, removed). No other hand-mixed tint in new work.
- The website has no dark mode.

### 4.4 Exports and charts (D4, C3; review 7)

Review 7 (Exports) ruled by Daniela on 27 Nov 2026: E1–E6 and the guide-set items D1–D6 in the decision artifact, with before/after samples built from the code with fake data and rendered in LibreOffice (artifact https://claude.ai/artifact/LdyDQqVRxUcvi7tHDXrmxc; audit: project doc `claude/exports-audit-2026-11-27.md`). Exports section closed.

| Name | Value | Use |
|---|---|---|
| Navy | `#0D3769` | Lines, title rules, left borders, section numbers, key numbers, wordmark picture |
| Gold | `#CAA229` | Bullets; second chart series |
| Steel | `#4A6587` | Secondary series, axis |
| Rule | `#B7C0CC` | Gridlines (one grey everywhere) |
| Success | `#2E8B57` | Positive outcome (one green everywhere) |
| Failure | `#C75549` | Negative outcome |
| Signal | `#A93C0A` | Alert kicker, citation marks, unverified figures |
| Orange | `#F05910` | The one highlighted value in a chart (E1) |

- **No orange in exports** except the logo and one chart highlight (C3, E1). Legacy (D1, D2 of review 7): PDF section numbers, title rule and bullets (export.py:2151, 2272, 2317); Word title rule and "Bottom line" border (export.py:2549, 2563); Word theme accent3 orange and accent6 retired `#45B876` (export.py:2600-2601); book deck placeholder dates in orange (book_export.py:422); the Quiet theme keeps accent2 orange in the colour picker only.
- **Charts (E1, D5; N22):** series order navy, gold, steel, signal, rule. Orange only for the one highlighted value (E1; today the code highlights in gold: export.py:2917, 3847; regatta_charts.py:226, 267, 310, 326). Gridlines `#B7C0CC` (Legacy E3E7ED, E6DED0, DDD8CF). Never matplotlib or Office default colours (`app/test_charts_brand.py`). The same holds for native (editable) charts in Excel, Word and PowerPoint: series order navy, gold, steel, signal, rule; one orange highlight; gridlines `#B7C0CC`; Arial; never Office default colours. Legacy: native charts use other colours today. The small REGATTA inside chart pictures is navy. Legacy orders: regatta_charts.py:43 (navy, steel, grey-blue, orange); export.py:2903 (navy, steel, rule, signal); regatta_docs.py:38 (orange third, retired green seventh). Success `#2E9E62` in regatta_charts.py:36 → `#2E8B57`.
- **Mark and wordmark placement (E2–E5):**
  - Cover or first page (E2, as today): PowerPoint cover mark 22 mm high top left on the cream band, wordmark picture beside it; PDF lockup 7 mm high top left of page 1; Word has no cover, only the header lockup.
  - Inner pages (E3, as today): top left. PowerPoint mark 8 mm high with the wordmark picture beside it, made larger so it reads (about 20 mm wide; today 13.9 × 2.0 mm); Word header lockup 26 × 6.5 mm; PDF header lockup 4.8 mm high.
  - Deck footer (E4, as today): "Regatta · date · page n", 11 pt.
  - Excel (E5): one lockup picture (mark and navy wordmark) 48 px high at the top of the Summary sheet; no text cell.
- **PowerPoint designs (E6):** Quiet is the only built-in design; a client may upload its own template. "Regatta (mark)", "Generic" and "Regatta (shell)" are removed. Legacy: they are still accepted (deck.py:48-52, 623-635; agent.js:2588-2590, 2663), and the web page sends `design: 'regatta'` until the options menu loads (agent.js:2589, 2594), so a reader who never opens "Export options" may get "Regatta (mark)" (from the code; to confirm in a browser).

### 4.5 Retired — never use

`#FF5A1F` · `#7E8DA6` · `#3A5BB0` · `#9A5B00` · `#E0B84A` · `#45B876` · `#2E9E62` · `#D9802A` · `#F3A95D` · `#F47A3D` · `#C55A11` · any colour not in this section.

### 4.6 Contrast

- Text at least 4.5:1 against its background. Navy on cream is 10.3:1.
- Field borders, control borders, focus rings and icons at least 3:1. Dividers (`--hair`, `--rule`) are decorative and exempt (C4).
- **Exceptions, website section 2 chart only (N3, N4):** the figure "71%" stays orange on cream (2.97:1, below 4.5:1); the chart dots stay Muted on cream (2.59:1) and orange (2.97:1), below 3:1. One more known case (N20, 6.2): while hovered, the text of a button on the lightest part of the hero photo falls to 4.29:1. Nothing else goes below these limits.
- Gold and the light `--ok` green are never used as text on light backgrounds (C3, C5).

## 5. Shape and spacing

Review 4 (Shape and spacing) ruled by Daniela on 26–27 Nov 2026: F1–F6g, with before/after captures (artifact https://claude.ai/artifact/KLtLuFXpgjCykkBWgzZw2c; audit: project doc `claude/shape-audit-2026-11-26.md`). Shape and spacing section closed.

- **Corners (D6c, F3, F6a):** 10 cards (`--r`), 7 inner elements (`--r-inner`), 4 small tags, 999 pills, 50 % circles, 0 square. The chat question bubble is 10, like cards (F3). Legacy: 6, 8 → 7 (menu items, sort button, rail buttons, idle "Stay" button); 12, 14 → 10 (chat bubble, idle card); 1, 3 → 4 (tags, citation label, watermark, running chip).
- **Spacing steps (D6b):** 2, 4, 6, 8, 10, 12, 16, 24, 32. Tokens: `--pad` 16 (was 14), `--gap` 8 (was 7) (F1). Legacy: 9, 7 → 8; 3 → 4; 5 → 6; 11, 13 → 12; 14, 18 → 16; 20, 22, 26, 28 → 24; 30, 34, 40 → 32 (F6b). 1 px only for hairline gaps. Rail and bar offsets (56, 64, 200, 208) are layout sizes, not spacing. The wordmark lockup keeps its own values.
- **Cards and the Home grid (F1):** card padding 16, gap between cards 8. The Home grid and view headers have 24 at the sides on a computer, 16 on phones.
- **Chat bubble (F3):** corners 10, padding 8 16.
- **Layout sizes (website):** section padding 96 (64 phones), column gap 64 (32 on phones, where columns stack), side padding 32 (24 phones), maximum width 1200 including the side padding, so content is 1136 wide (F6f). Privacy page Legacy: 120 → 96, 80 → 64, 48 → 32 (F6f). Top bar 52 high on a computer, 48 on phones; hero arrow button 48×48; chart switch 26 high inside a 32 track (N14).
- **Tap targets (F5):** at least 44×44 on touch (`pointer: coarse`), app and website. The tap area may be larger than the drawing; the drawing does not change. **Tap areas never overlap.** Where two would, the controls get space (menu rows 44 high on touch; the two thread-header buttons spaced apart). Where they cannot, each area stops halfway between them (thread-row "more" button 32 wide, inside its row; chips inside answer text one line high). The website logo link is 44 high on phones. When built, the thread "more" menu still opens from its button. **Exception (N2):** a link inside a sentence (6.3) keeps the height of its line, about 20 px in a 27 px line, in the app and on the website. It cannot grow without covering the lines above and below.
- **Lines (C2, F2, F6e):** 1 px for lines, dividers and tab underlines. 3 px for bars: left accent bar (gold `--accent`, `--sig` or `--ok`; never orange), alert rules, toast bars, and the selected-row bar. No 2 px or 4 px lines. Focus rings: 2 px app, 3 px website (6.5). Legacy: 2 px tab underlines and quiet left rules → 1; 2 px alert rules → 3; toast error bar 4 → 3; timeline dot ring 1.5 → 1. When the document-panel tabs move to 1 px, their row is adjusted so the selected tab's underline still shows (F6e).
- **Selected row (F2):** thread rows and asset rows in the sidebar carry a 3 px bar, `--hl`: navy in light, gold in dark (both rows). Asset rows have 12 side padding.
- **Dividers:** `--hair` inside a panel, `--rule` between panels (web: `--line`).
- **Breakpoints (D6d, F4, F6c):** app 600, 760, 1100, 1280 (1600 reserved); website 720. 599 and 759 are allowed as the "below 600 / 760" pair. Home grid: 3 columns from 1100, 2 from 600, 1 below (F4; 1180 retired). **Exception (F4):** 900 — below it, with a document panel open, the chat hides and calendar rows stack, until the panels below 1100 are designed. Legacy: 640/641, 660 → 600; **Exception (N30):** 380, only for the sign-in mark and wordmark on very small screens (section 1); the sign-in and admin pages follow the app (their 900, 1179, 1180 go) (F6c).
- **Shadows (F6d):** menu `0 10px 30px var(--shadow)`; popover `0 16px 38px var(--shadow)`; modal `0 20px 50px rgba(0,0,0,.25)` — also the report sheet and the idle card; side panel: its own directional shadow, kept as today (X2); ask box and composer underlay `0 3px 0` / `0 2px 0 var(--track)`; website (N9): demo card `0 0 0 1px var(--navy-12), 0 24px 60px -24px var(--navy-35)`; hero title `text-shadow: 0 1px 18px var(--deep-45)`; hero arrow `drop-shadow(0 1px 6px var(--deep-55))`. Never `--pop` as a shadow colour. A bar drawn as an inset shadow counts as a bar (3 px). Nothing else.
- **Layers (z-index) (F6g):** content 1, citation bar inside content 3, side panel 20, toast 24, popover 25–26, menu 30, dialog 50, deep sheet 60, idle card 61, top 70 (pick menus, thread options menu). Web bar 40. Nothing above 70. Legacy: thread options menu (`.menu.thm`) 120 → 70; nothing visible changes (the account menu closes when another menu opens).

## 6. Components

1. **Buttons — two sizes.** Regular (page forms, dialogs): pill (999), 15/600 web, 14/600 app, height 48 web / 44 app. Compact (inline edits, message editor, admin, tables, the website's top bar): pill (999) (B1), height 32, 13/600, sentence case, padding 0 12, gap 8; tap area 44 on touch. **Exception (C4b, approved with captures 25 Nov):** the sign-in page keeps its current button (7 px corners, not pill); its fields follow the standard (6A Forms). Primary: navy fill, cream or white text (dark mode: cream fill, dark text). Secondary: outline 1 px navy; quiet = text only. Danger (R4): signal `#A93C0A` fill, white text, in light and dark. Hover in light: `--sig-deep` `#7F2D07` (N28). Hover in dark: Open ⚑ (waits for the owner's ruling). Compact fields (same places): the standard underline, 36 high, 15 px.
2. **States.** Hover: app `--raise` background (cards: border `--ink`, R1); web opacity .65 (known, N20: on the lightest part of the hero photo the button text falls to 4.29:1 while hovered). Pressed: same as hover, no movement. Disabled: opacity .5, default cursor, no hover. Selected: `--hl` — navy in light, gold in dark (C6). Never orange.
3. **Links (S4; N1).** A link inside a sentence has a 1 px underline in the line colour, offset 3; hover turns the underline full text colour. "Inside a sentence" means: the link has words of running text before or after it in the same paragraph, list item, note or table cell. A link that stands alone has no underline: nav and footer links, buttons, "Back to Regatta", a contents list (the privacy index), the /home/ bridge link, and a table cell that holds only the link. On the website, standalone links show hover as in point 2. Visited looks the same as unvisited. No palette colour tells a link from the text next to it, so inside a sentence the underline is the only sign: never remove it there.
   The rule is the same in the app. Inside a sentence: answer text, a bare address or an [n] citation, the text of a document preview, "Activity logs" in the admin intro. Standing alone, no underline at rest and a thin underline in the text colour on hover: the "Export · PDF · Word… · Options" row, "Show the whole record", "Clear all", the Sources list, web page titles, the sign-in links, "Back to Regatta". An action drawn as a link follows the standalone rule. Links never change colour on hover.
   **Exception (N21):** inside an exported Excel file a link keeps Excel's own underline, so the reader sees it can be clicked; its colour is navy.
4. **Form fields (D8; Daniela 25 Nov: one version only).** Every form, in the app and on the website, uses the website's field: underline only, 48 high, 1 px line, placeholder Muted, same hover; focus shown by the underline turning full text colour, no ring. App colours come from its variables (light and dark). No second field style. Full spec: section 6A.
5. **Focus ring (everything that is not a field).** App: 2 px `--ink`, offset 2. Website: 3 px navy on light, light text colour on dark, offset 3. Never orange.
6. **Cards.** 10 px corners, 16 padding (F1), `--surface` or cream, 1 px `--hair` line or the card shadow. Document cards: 3 px gold `--accent` left bar (C2).
7. **Tabs and switches.** App tabs: 12/600 uppercase .06em, 1 px `--ink` underline when on (F6e). Web switch: pill, navy fill and cream text when on, 44 px hit area.
8. **Navigation.** App: 56 px rail with the mark, 40×40 buttons (44 tap area on touch, F5). Web: fixed cream bar, logo left, "Open Regatta" compact button right (N15); footer on deep navy, 13 px: text Muted, links Light, 1 px top line.
9. **Tables.** Header = label style (13, 600, uppercase, .06em), 1 px line under it, 1 px hair rows, no vertical lines. Zebra .03 (app). Numbers right-aligned, tabular. Phones: on the website a table of up to 3 short columns keeps its columns (the comparison table, N16); a wider table stacks. App: scroll sideways (no cards, about 3 text columns per screen). Tall tables: cut at a set height, header fixed, vertical scroll inside. Too wide: horizontal scroll inside the chat's margins, soft shade at the cut edge. Scrollbars: item 23. Cited row: 3 px gold bar, `--raise` tint (C2).
10. **Notices and toasts (S3).** One pattern: 3 px left bar, `--surface` card, `--ink` text; error bar `--sig` (gold in dark), ok bar `--ok`; toast top-centre, 5 s (X3). Error text says what happened and what to do, in at most two short sentences (K2, section 9).
11. **Dialogs.** `--bg` light / `--pop` dark (X1), 10 px corners, modal shadow, width 380–480, primary button right, Esc closes, focus returns. Two veils only: soft navy .55, deep navy .86 (dark: black .55 / .80).
12. **Menus and popovers.** `--bg` light / `--pop` dark (X1), 1 px `--rule`, popover shadow. Menu item 13 px, padding 8/12, radius 7, hover `--raise`; 44 high on touch (F5).
13. **Tooltips.** Native `title` only. No custom tooltip.
14. **Tags and status.** Tag: pill, 11/600 uppercase, 1 px `--rule`. Dashed border only means "mock / not final". Status dot 7 px: `--ok` on, `--ink2` .45 off.
15. **Avatars.** Initials only, circle 28 (34 in menus), `--ink` fill, `--bg` text, 11/600. No photos.
16. **Empty states.** One short line in `--ink2` 13 px. Where the reader can act, it says what to do next; where data is missing, it says so in plain words (K3, section 9). No icon, no illustration.
17. **Loading (S1).** One loader: the three-sail wave (section 7). Blinking caret only inside streaming text, drawn as a CSS bar (I15). No dots, no skeletons, no progress bars.
18. **Lists.** Round bullets in `--ink2` (website: Grey), 16 px indent, 8 px between items. Numbered only when order matters. Exception (N17): the marketing lists of the home page (capabilities, investors) have no bullet.
19. **Charts (app).** Dot 10, line 2, axis text 11 tabular, gridline `--rule`, median line in `--ink` (never orange), native `title` for values. Export charts: 4.4.
20. **Opacity.** Disabled .5; queued .62; nothing else in new work.
21. **Motion.** App 140 ms (`--fast`) and 200 ms (`--move`); web reveals 520 ms for each piece; the pieces of a section start one after another, and a whole section is done in about 1 s at most. Exceptions in the app, as built (N27): the welcome animation on the Home and the sign-in page (sails 1.1 s, letters 0.55 s, then 0.5 s and 0.3 s); the highlight of a cited passage in the document panel (3.4 s, fading out). The loader (1.3 s) and the streaming caret (blinks every 1.1 s) loop as section 7 says. Nothing else in the app is longer than 200 ms. Every animation has a `prefers-reduced-motion` fallback: no movement, video paused on its poster.
22. **Flexible panels (app, desktop only; Daniela 23 Nov, draft branch `cuenta-b/flexible-panels`).** From 1100 px wide. Below 1100 and on phones nothing changes (760–1100: sidebar fixed 240).
    - Two dividers: sidebar | chat and chat | document. Drag to widen or narrow each side.
    - Widths: sidebar 220–420 (default 272); chat min 340, starts at 460; document min 360. The app remembers the width the user left, per browser.
    - Divider: 12 px hit area that does not cover the column's scrollbar; `col-resize` cursor. Line 2 px: hidden at rest, `--rule` on hover and while dragging, `--ink` on keyboard focus (plus a 2 px `--ink` ring). Never orange.
    - A click on the chat | document divider collapses the document. It stays as a 32 px tab on the right edge with the document name written top to bottom, 13/400 `--ink2`, `--bg`, 1 px `--hair` left line, hover `--raise`; click or Enter reopens it. Double click restores the default width.
    - Keyboard: `role=separator`, arrows 16 px, Shift+arrows 64 px; Esc cancels a drag. 140 ms, none under reduced motion.
23. **Scrollbars (app; Daniela 23 Nov option 2, 25 Nov on tables).** One design everywhere: thin, 6 px, round (999), no track, no arrows. Hidden at rest; it appears on hover or keyboard focus of the area, then `--ink2` on hover of the bar and `--ink` while dragged. Applies to the chat, sidebar, document panel, tables, search, report sheet and text boxes. Tables follow the same rule: the bar appears when the pointer is over the table and rests hidden; the soft shade at the cut edge stays. Thumb colour at rest: light `--rule`; dark `--ink2` (SB1; 9.6:1), turning `--ink` on hover and drag. `scrollbar-gutter: stable` on the chat, thread list and document so nothing shifts. Firefox: thin. Draft branch: `cuenta-b/scrollbar-options`.

## 6A. Standard components (one version each)

Daniela, 25 Nov 2026: asset cards, dropdowns and menus, pop-ups and forms have one fixed design each, shared by app and website. Build them as they are. No second version. Full specs with captures: project doc `claude/brand-std-components-2026-11-25.md` and the guide artifact.

**Asset card** (reference: the lobby card). Anatomy: header (rank 12/600 upper `--ink2`, name Tenor 19, risk label 12/600 upper — risk text colour, 4.2), sector 13/600 upper, company 13/600 upper `--ink2` (N25), phase with the trial id and the drug name on one line, 12 `--ink2` (N25): phase 10/600 upper `--ink2`, trial id bold `--ink`, drug name 12 `--ink2` (Legacy: phase 10 → 11, D6a; trial id in the browser's bold → 600, T6), question 14 (up to 3 lines), figure Tenor 36 in the risk text colour (`--sig` light, orange dark; N23) with caption 13, footer (date 13/600, "Why" row 12/600 upper). Box: padding 16, gap 8, radius 10, 1 px `--rule`, `--bg` light / `--surface` dark, no shadow. Grid gap 8; 3 columns from 1100, 2 from 600, 1 below (F4). Whole card is one link. Hover: border turns `--ink`, 140 ms, no lift (R1). Focus ring 2 px `--ink`. Row form (search, calendar, sidebar): same type, no box, padding 8/12, 1 px `--hair` between rows, hover `--raise`. No figure → "No estimate yet" in `--ink2` 13.

**Dropdown / menu** (reference: the pick menu). One component: trigger + menu. No native `<select>`. Trigger: 36 high (44 touch), padding 0 12, radius 7, 1 px `--rule`, label 14, chevron 12 (down closed, up open); hover and open: border `--ink`. Quiet trigger in header bars: no border until hover. Menu: `--bg` light / `--pop` dark (X1), 1 px `--rule`, radius 10, padding 6, menu shadow, min width = trigger, max 320. Item 36 high (44 touch), padding 8/12, radius 7, 13 `--ink`, check on the current value, hover `--raise`. Group header 11/600 upper; separator 1 px `--hair`. Keyboard: arrows, Enter, Esc returns focus. Opens below, flips up if no room, never off-screen.

**Pop-ups** (reference: the share dialog). Dialog: soft veil; box `--bg` light / `--pop` dark (X1), 1 px `--rule`, radius 10, modal shadow, padding 24, width 420 (380–480); title Tenor 19; body 14 `--ink2`; close = SVG X 16 in a 36 button top-right (44 tap area on touch); buttons right, primary on the right, 44 high. Esc closes, focus trapped and returned. Phone: full width less 32, buttons stack. Large form (report): width up to 820, deep veil, modal shadow (F6d). Idle card: same box, no X, modal shadow (F6d). Toast: S3 pattern, top centre, 5 s (X3), one at a time; the error bar is a straight 3 px bar (not curved by the corner). Side sheet: 240–264 wide, `--bg`, 1 px `--hair` edge, its current directional shadow (X2).

**Forms** (reference: the website's form). Label above (web 15/600 upper .1em; app 13/600 upper .1em), field 48 high, no box, 1 px underline (`--field`: navy 55 % light, steel `#5D7590` dark; the website's only field is on navy and uses `--light-40`), text web 17 / app 15. Hover: no change on the field. Focus: underline turns full text colour, still 1 px, no ring, nothing moves. Disabled .5. Error (R2): the line turns `--sig` (gold in dark and on the navy website) and one 13 px message under the button says what happened and what to do (at most two short sentences, K2), in the alert text colour (4.2); `aria-invalid`, focus goes to the first wrong field. Lists: field-shaped trigger opening the standard menu. Checkbox and radio: 16 round. Button: pill under the last field (sign-in: its kept 7 px button, C4b); message line under it, 13. Fields 24 apart. Message editor text box: 48 high minimum, grows with the text (B3). **Inline rename (B2):** underline field 15, 48 high; compact buttons under the field, right-aligned, Cancel (secondary) on the left, Rename (primary) on the right. Applies to every field. **Exception (R3; N26):** the Home ask box and the chat composer keep their box, and the box does not change on focus: the text cursor is the sign. Their Ask/Send button is being redesigned (separate proposal).

## 7. Icons and symbols

One family for both products. Rulings I1–I10 (25 Nov). Review 5 (Icons) ruled by Daniela on 27 Nov 2026: I11–I17, with before/after captures (artifact https://claude.ai/artifact/UXrQBhzJ4kxA2hPoZj9hWP; audit: project doc `claude/icon-audit-2026-11-27.md`). Icons section closed.

| Item | Rule |
|---|---|
| Style | Outline (stroke) icons. Two solid exceptions: "more" (three dots) and "stop" (square) (I10). |
| Grid | 24×24 viewBox, shapes inside 20×20. |
| Stroke | 1.6 everywhere (I1). Web hero cue and web table marks: 2.4 on dark, checks and X alike (I14). |
| Ends | `stroke-linecap: round`, `stroke-linejoin: round`, on every icon. |
| Sizes | App 12, 16 (default), 20 (I2). Off-scale sizes go to 16: 13, 14, 17, 18 (I11). Chevrons in small dropdown triggers ("Overview", effort) are 12 (I11). Web 24 (default), 26 hero cue only (I9). |
| Colour | `currentColor` only. Quiet = `--ink2`, active = `--ink`. States: `--sig` error, `--ok` done. Web "yes" on navy = gold. Never orange (I8). |
| Chevron | One drawing (`m6 9 6 6 6-6`, down). Other directions by CSS rotation. Down = closed menu; up = open menu; right = forward or closed section; a section opens by turning right → down (90°, 140 ms). Left (back, collapse) is the same drawing rotated. The web hero cue uses this drawing too. |
| Disclosure | Chevron only (I3). Closed points right, open points down (I12). 12 px inside text (steps, "How this was found", project and Outputs toggles); 16 px on cards and records (I12). CSS triangles (`.tri`) and the text `▾` retired. |
| Arrow | One drawing (up). As an icon of its own it is used only for send. An arrow that is part of another drawing (share, download) is allowed (N28). Back and sort use the chevron (I7): "Back to Regatta" with a left chevron 16; sort direction with a chevron 12. |
| Close and remove | SVG X, never the text `×` (I4). Close buttons 16; remove buttons on chips (attached file, project copy) 12, inside the same button. |
| Status | Steps: SVG check (`--ok`) and X (`--sig`), 16 (I5). Warning: SVG triangle (`M12 4 2.8 20h18.4z`, `M12 10v4`, dot), `--sig`, for both the checker flag by a figure and the unsourced-sentence mark (I6, I13): 12 inline in text, 16 standalone. |
| Streaming caret | A CSS bar: 2 px wide, 1em tall, `currentColor`, blinking every 1.1 s (opacity). Never the `▍` glyph (I15). |
| Web demo | Steps: SVG check 16 when done, a drawn dot while running (I16). Demo icons use the app drawings (paperclip, book) at 24. |
| Text glyphs allowed | `·` separator, `…` ellipsis, dashes (Momo, S2), `→` only inside sentences ("A → B") (I7), `×` only in numbers ("2×"), `•` only in exports, `©` only in the website footer (N19). |
| Not allowed as text | `✓ ✕ ⚠ ← ↑ ↓ ■ ▾ ▸ ▍`, an on-screen `•`, and emoji. They fall back to system fonts. |
| Tap target | The icon may be small; its button has a 44×44 tap area on touch, never overlapping a neighbour's (F5). |
| Library | No icon fonts or outside libraries. Icons live in one place per product (the app's `IC` object; one copy for the web). Each icon is drawn once: no second drawing of the same meaning. Filter and Sort keep one shared drawing until a sort icon is proposed. A new icon is proposed first (section 14). |
| Loader | S1: the three-sail wave, 50 / 20 / 14 px, 1.3 s, three brand colours, never cream (I17: 22 removed, nothing used it). The idle card uses the same sails drawing. Legacy: `.rg-think.on-dark` (cream sail, unused) removed; idle card's own sails copy (agent.js IDLE_SAILS); thread-row loader at 22 (live.css). |

## 8. App icons and share image

Review 6 ruled by Daniela on 27 Nov 2026 (L3–L7; D1, D4), with captures (artifact https://claude.ai/artifact/5o7NLkpz4dQbsCZWyJWoXZ). Same rules for the app and the website.

- **Icon (L3):** the three-sail mark, unchanged, on a cream `#F5EEE3` square. Tab icons 32 and 64: cream square with soft corners (6 and 12 px), mark about 84 % of the width. Home-screen icons 180, 192 and 512: full cream square (the phone rounds it), mark about 72 % of the width. Mark centred. No circle, no white or cream sail, no navy tile. Legacy: transparent favicons (both products); website `apple-touch-icon.png` navy `#071833` with a near-white sail (forbidden, D1); website `favicon-192.png` off-centre.
- **Set (L4):** each product ships 32, 64, 180 (`apple-touch-icon`, with `sizes="180x180"`), 192 and 512 PNGs, an SVG favicon, and a web manifest: `name` and `short_name` "Regatta", icons 192 and 512, `theme_color` and `background_color` cream. The website's manifest (`site/site.webmanifest`) stays as it is today (N19): `name` and `short_name` "Regatta"; icons `favicon-192.png` (192) and `icon-512.png` (512), both PNG; `theme_color` and `background_color` `#F5EEE3`. It sets no `start_url`, `display` or `scope`, and no maskable icon. Legacy: the app has only the SVG and a 64 PNG.
- **SVG favicon (L3, L7; N19):** the mark on the cream square with soft corners, like the tab PNGs; no metadata (no c2pa, editor or id data).
- **`theme-color` (D4):** website cream. App cream in light and `#01060F` in dark (two meta tags with `media` for the colour scheme). Legacy: the app has none.
- **Share image (L5, L6):** one image for both products, 1200×630, cream, the mark above REGATTA (Playfair Display SC, .06em, navy), nothing else. App and website both link it with `og:image` and `twitter:image` (`summary_large_image`); the app's title is "Regatta". The app image shows the brand only, never data. Inside the image (X3, 1 Dec 2026): mark 184×132, REGATTA at 144 px, 42 between them, centred. Legacy: website `og.png` is a navy frame around an app mock; the app has no share tags.
- **Share tags per page (W1):** the website's home and privacy pages carry the share tags and the cream image; `og:image:alt` describes the cream image (Legacy: it describes the old app mock). Thanks and 404 stay noindex, with no share tags. /home/ is a noindex redirect to / with none.
- **Logo for search engines (W2):** the website's JSON-LD `logo` is the 512 cream icon (PNG). Legacy: favicon-192.png (transparent); JSON-LD `image` still points to the old og.png.

## 9. Copy style (how things read on screen)

Review 9 (Copy style) ruled by Daniela on 30 Nov 2026: K1–K4 and the guide-set items D1–D5 in the decision artifact, with before/after captures of copies of both products (artifact https://claude.ai/artifact/TdQQkU9N5B66xtnHeyiCZ1; audit: project docs `claude/copy-audit-2026-11-30.md`, `claude/copy-audit-app-2026-11-30.md`, `claude/copy-audit-web-2026-11-30.md`). K5, K6 and part of D1 are Momo's (below). Copy style section closed.

- **Case (D1):** buttons, titles, menu items, tabs and dialog titles in sentence case ("Ask again", "My projects"). Capitals only through CSS, for labels. The wordmark REGATTA is live text and keeps its capitals (section 1). Legacy: "ASK" typed on the Home button (shell mock :329, build_app.py:143-144), "My Projects" (agent.js:2269, 2325), "chain BROKEN" (server.py:8096). Whether the Home Ask button shows in capitals (by CSS) or as "Ask" is Momo's call (D1). Website demo "ASK" (index.html:405): a note for Momo.
- **Ellipsis:** the "…" character, never three dots (section 7). Legacy: Home placeholder (shell mock :327).
- **Page titles (K1):** middle dot, brand first, in both products: "Regatta · Privacy policy". A page title uses the same words as the page heading ("Regatta · Page not found"). Legacy: website em dash (home, privacy, and their `og:title` and `twitter:title`; privacy has the brand last) and pipe (thanks, 404); app sign-in "Regatta · sign in" (server.py:7701) → "Regatta · Sign in". The website home title text is Momo's: a note for her with this rule. Email subjects and calendar feed names keep "Regatta: …".
- **Errors (K2, D2; 6.10, 6A):** at most two short sentences: first what happened, then what to do ("That email and password do not match an account. Check them and try again."). Never raw server text, status codes ("HTTP 500"), file paths, commands, a "Failed —" or "Error:" prefix, "Oops" or "!". The technical detail goes to the log. Legacy (app): 17 messages say only what happened, 7 show technical text (export menu, admin pages, server faults), 1 has three sentences; list in the app audit, section 6. Website: the send-failed message (two sentences) fits K2; it drops "Please" and "us at" only if Momo agrees (it is on the home page).
- **Empty states (K3; 6.16):** one short line. Where the reader can act, it says what to do ("No chats in this project yet. Ask a question to start one."). Where data is missing, it says so in plain words, with no invented step ("No odds for this trial yet."). Never internal words ("folder", "events file", "structured", "cuts"). Legacy: list in the app audit, section 6b. The website 404 is fine as it is: its "Back to Regatta" link is the next step.
- **Words (K4):** "chat", never "thread", in menus, toasts, dialogs and screen-reader labels ("Pin chat", "Delete this chat?"). Legacy: agent.js:2335, 2388, 2414; shell mock :311, :574.
- **Percent and units:** `95%` (no space). Units with a space: `1.3 s`, `20 MB`. Both products follow this today.
- **Momo decides (S2, K5, K6):** dashes for empty values; date formats; contractions, quotes and spelling; number wording ("points" or "pts", "Forecast (%)" or "Forecast %", decimals, thousands). The audit lists what is used today; it goes to Momo only with the owner's OK.
- English only, left to right. Both products follow this today.
- Texts on the website's /home/ are Momo's: note problems for her.
- **Emails (D3):** plain text, from "Regatta <address>", with "Regatta" on the last line. Today the app sends one email, the alert digest (mail_alerts.py:327-354). Legacy: no display name, no signature.
- **Website privacy page (D5):** the contents list uses the same words as its headings. Legacy: "Cookies" and "Changes" (headings "Cookies and tracking", "Changes to this policy").

## 10. Images

Review 8 (Web and images) ruled by Daniela on 30 Nov 2026: W1–W6 and the guide-set items D1–D4 in the decision artifact, with captures of a copy of the website at 1440 and 390 (artifact https://claude.ai/artifact/NpMfUCAWwafapD15tcuZ6H; audit: project doc `claude/web-images-audit-2026-11-27.md`). Web and images section closed.

The "no images" rule is removed (Daniela, 25 Nov, with Austin's OK). Photos and film are allowed on the website: today the hero film (muted, looping, with poster) and two team photos.
Navy background stays. No stock-looking photos. Partner names and investor logos stay Austin's call.
- **Hero film:** muted, looping, `playsinline`, poster shown first; phone variant; no film on save-data or 2G. The poster frame stays as today (W6). With reduced motion the film never starts: it stays on the poster (D4; Legacy: autoplay can play a moment before the script pauses it, index.html:337-347, 556-558).
- **Team photos (W5; N18):** navy monotone, round, as today; 264 px source (no more than 2× the shown size), width and height set, lazy, with alt text. A change of treatment needs the owner's OK and the people's agreement.
- **Every image:** width and height set, lazy below the first screen, alt text, a source no more than 2× its shown size. Unused files are removed (Legacy: assets/regatta-app.png).

## 11. Rules for changing the app

Review 10 (Process) ruled by Daniela on 30 Nov 2026: P1–P8 and the guide-set items D1–D3 in the decision artifact (artifact https://claude.ai/artifact/KcMUS3G3rkRWhmWpDoL9Cd; audit: project doc `claude/process-audit-2026-11-30.md`). Sections 11, 12, 14, 15 and 16 follow it. Process section closed.

1. Colours come from the named variables. Never type a colour value in new work.
2. Sizes from section 3; typefaces from `--fh`, `--fb`, `--fm`.
3. New styles go in stylesheets as classes. No new inline styles.
4. Every new colour has a light and a dark value.
5. Corners, spacing, breakpoints, tap targets, lines, shadows and layers from section 5.
6. Logo, app icon, orange, icon and export rules (sections 1, 4, 7, 8) always apply.
7. Before removing, renaming or reusing anything on the page, search for its readers.
8. **Who approves (P1).**
   - Daniela's own sessions: anything a reader sees needs her OK before the PR opens, with before and after captures: computer and phone, light and dark (the website has no dark mode: light only). Exports: a sample of each changed format, opened in real Office before approval where possible.
   - Everyone else in the app (Momo's side, Austin, Manish and their sessions): follow this guide, run the brand check (rule 10) and write "FOR DANIELA TO REVIEW" in the PR. The PR does not wait for her (ruling D9 in the app's `DECISIONS.md`). Daniela reviews it after the merge, on the test server. Anything off the guide is fixed in a separate PR by her sessions.
   - Every PR that changes what a reader sees carries "FOR DANIELA TO REVIEW".
9. Do not tidy legacy values in passing. Clean-ups are their own proposal (section 16).
10. Run the brand check (`checks/check_brand.py`) on the changed lines; paste the result in the PR (P3). It sits in the checks folder, so the usual checks loop runs it. It reads sizes, typefaces, weights, colours, corners, orange on states and lines, and inline styles. It does not see the logo, icons, copy, components, spacing, shadows or exports: check those by eye. Until the PR that brings `BRAND.md` and the check into the app is merged, the app has no check: every visual change is checked by eye against the master, and the PR says so.
11. If a change needs something that is not in this guide, stop and propose it (section 14). Do not invent a value "close enough" (D1 of review 10).

## 12. Rules for changing the website

1. App rules 1, 2, 5, 6, 7, 9, 10 and 11 apply the same way. The check is `tools/check_brand.py`; it runs by itself on every PR (P3).
2. The website is Daniela's repository: every visual change, by anyone, needs her OK before it merges, with a capture per change (P1).
3. Shared styles live in `site/assets/site.css`. A page keeps only its own layout.
4. Every section title is 44 (32 on phones). Exception (N11): the section headings of the privacy page are 28 (24 on phones).
5. /thanks/ and 404 stay minimal: no header, no orange bar.
6. Texts on /home/ are Momo's.
7. Navy background is Austin's ruling; cream and deep sections as in 4.3; images follow section 10; partner names and investor logos are Austin's call.
8. Each changed page is opened at 390 and 1440 px before the PR.
9. The repository's `.claude/CLAUDE.md` names this guide and rule 6. Legacy: on main it names neither; both are added in the PR that brings `BRAND.md` (D3 of review 10).

## 13. Correct and incorrect

| ✅ Correct | ❌ Incorrect |
|---|---|
| `color: var(--ink)` | `color: #0D3769` in new CSS |
| `font-size: 15px` (app body) | `16px` or `13.5px` |
| `font-weight: 600` | `500` or `700` |
| Big number in Tenor Sans 36, line height 1.1 | Big number at 40 or 44, or in Playfair |
| Wordmark `.06em` | Wordmark `.14em` or `.12em` |
| Focus ring in `--ink` or navy | Orange focus ring, also in dark mode |
| Three-colour mark on cream | Cream or white sail; mark on a white circle |
| App icon: three-colour mark on a cream square | Navy icon tile, white sail, transparent tab icon |
| Share image: cream, mark and REGATTA | Screenshot of the app in a navy frame |
| REGATTA as live text, Playfair Display SC | REGATTA as an image on a page; Cormorant SC |
| Export wordmark as a navy picture | REGATTA as a text cell or live text in an export |
| Section title 44 / 32 (web) | Section title 48 |
| Gold or signal left bar, 3 px | Orange bar or divider; 2 px or 4 px bar |
| Dark-mode alert: gold bar, cream text | Orange alert bar or orange alert text in dark (risk labels and figures are orange there, N23) |
| Export rules, borders and section numbers in navy; gold bullets | Orange rules, borders, numbers or bullets in exports |
| Chart series navy, gold, steel, signal, rule; one orange highlight | Orange as a normal series; a gold highlight; default colours |
| Word headings 24/15/13/12; header and footer 9 pt | 12.5 or 11.5 pt headings; 8 pt header |
| PowerPoint table at 11 pt or more, split over slides | Table shrunk to 9 pt or less |
| A named tint (`--raise`) | `rgba(240,89,16,.12)` typed by hand |
| SVG chevron, 1.6 stroke, round ends | Text `▾`, CSS triangle, 1.8 stroke |
| SVG close X | Text `×` as a close button |
| Icons at 12, 16 or 20 (app) | Icons at 13, 14, 17 or 18 |
| SVG warning triangle, `--sig` | Text `⚠` |
| CSS caret bar while an answer streams | The `▍` glyph |
| `--warn` variable | `#9A5B00` typed by hand |
| Thin 6 px scrollbar, hidden at rest | System bar with arrows; a bar shown at rest |
| Card padding 16, gap 8; chat bubble corners 10 | Padding 14, gap 7; bubble corners 14 |
| Spacing on the steps (24, 32) | 20, 28 or 40 typed by hand |
| 44 px tap areas on touch that never overlap | Tap areas under 44, or overlapping a neighbour's |
| "Regatta · Privacy policy" | "Privacy policy — Regatta"; "Regatta \| Thank you" |
| "Ask again" typed, capitals by CSS | "ASK" or "My Projects" typed |
| "The export did not finish. Try again." | "Failed — run python3 pilot/run_pilot.py setup"; "HTTP 500" |
| "No odds for this trial yet." | "No structured odds in this folder." |
| "Pin chat" | "Pin thread" |
| New value proposed to the owner first | "Close enough" value in a PR |
| A "BRAND:" row on the task board, with a capture | An edit to `BRAND.md`; a "BRAND:" row on the question board (deleted after 24 hours) |

## 14. How to propose a change

1. Nobody edits this guide or any copy of it except the owner (Daniela). A Claude session never does it on its own (D1 of review 10).
2. To propose (P5): a row on the task board (`Claude outputs/TASKS.md`, branch asset-pages, app repo), owner Daniela, starting "BRAND:". Say what, where, why, with a capture. Not on the question board: its rows are deleted after 24 hours. This is the one use of the task board that stays for Daniela's sessions.
3. Claude sessions do the same.
4. Daniela rules in chat. If she approves, the guide is updated first — the master, then its copies (section 16) — then the change is made.
5. Every version gets a number and a date; the change log stays at the end. 2.0 is the full review. Each later batch of rulings is 2.1, 2.2 and so on. A 3.0 needs another full review (D2 of review 10).

## 15. PR checklist

**In the PR (P6) — six lines:**

- [ ] "FOR DANIELA TO REVIEW", and one line on what changes for the reader.
- [ ] Before and after captures: computer and phone; light and dark in the app, light only on the website. Exports: a sample file.
- [ ] Brand check result pasted (sizes, typefaces, weights, colours, corners, orange).
- [ ] Checked by eye, what the check cannot see: logo, icons, copy style, standard components, spacing.
- [ ] No legacy value copied. No clean-up mixed in. Readers searched before removing or renaming.
- [ ] Web only: pages opened at 390 and 1440. /home/ text untouched.

**Reviewer's reference (not pasted in the PR):**

- Typefaces from section 2; sizes on the scale; weights 400/600.
- Colours from variables; dark value for each; nothing retired; no hand-mixed tint.
- No orange on states, lines, bars, icons or exports (one chart highlight only).
- Logo: three colours, exact drawing, navy sail unchanged, no light sail, no circle, a size from section 1.
- App icons and share image from section 8 (cream square, full set, manifest, theme-color, no metadata).
- Exports from 4.4: wordmark picture, mark placement, chart order and highlight, Quiet only; sizes from section 3.
- Corners, spacing, breakpoints, tap targets (44, no overlap), lines (1 / 3 px), shadows, layers from section 5.
- Icons from section 7: one family, one drawing per meaning, sizes 12/16/20 (web 24/26), `currentColor`, no text symbols.
- Focus visible: ring, or the field's line (D8).
- Copy style from section 9: sentence case, titles "Regatta · …", errors and empty states, "chat", no technical text.
- Web: navy background, images per section 10.
- Standard components (6A) used as they are; no second version.

## 16. Where the guide lives, who can edit, and coming into force

**One master (P2).**

| Copy | Place | What it holds | Who edits |
|---|---|---|---|
| Master | Project doc `claude/brand-guidelines.md` | The full text | Daniela |
| App copy | `BRAND.md` in `regatta-app/regatta` | Full copy made from the master, same version number | Daniela's PR, merged by Momo |
| Web copy | `BRAND.md` in `regatta-app/regatta-website` | Full copy made from the master, same version number | Daniela |
| Skill | "guia-de-marca-regatta" | Short: how to use the guide and where to read it | Daniela, through the Organización project |
| Visual | Guide artifact (private; shared read-only) | Samples only, with its version number | Daniela |

- A change is written once, in the master. The copies are made again from it.
- Every copy starts with: "Version N — date. Owner: Daniela Morales. Do not edit. Propose changes on the task board."
- If two copies differ, the newest version number wins and the owner is told.

**Protection (P4; D11 changed).** Nobody but the owner touches the guide.
- CODEOWNERS in both repositories: `BRAND.md` and CODEOWNERS itself belong to `@danimoralesarcila`. GitHub then asks for her review when either file changes. It is a notice, not a forced block: the app's plan does not allow a forced one, and on the website a forced one would block her own PRs. In the app the file travels in the same PR as `BRAND.md`; Momo merging it is her agreement.
- Two more guards (the owner's comment on P4, confirmed with her OK of 30 Nov): each repository's `.claude/CLAUDE.md` says that no session edits `BRAND.md`, CODEOWNERS or the brand check's values; and the scheduled PR watch reports any PR or commit that touches them. The watch change is asked for in the Organización project.

**Coming into force (P8).** A version is in force from the day of the owner's OK in chat, with that date. That day: the master, the visual artifact and the project memory are updated; the skill change is asked for in the Organización project. The repository copies, the brand check and CODEOWNERS arrive by PR as soon as PRs can open: the website on Daniela's "ok"; the app merged by Momo. Until a repository has its copy, the master wins.

**Clean-ups (P7).** Legacy values stay Legacy until their clean-up. Clean-ups are built by Daniela's sessions after the version is in force, by area of the code, each PR independent, with before and after captures for her:
1. Website: styles and icons (Daniela's "ok").
2. Website: copy and page data (Daniela's "ok").
3. App: stylesheets — colour, type, shape and components.
4. App: icons.
5. App: page head, logo and app icons.
6. App: copy.
7. App: exports.
The app PRs open when the code freeze ends; Momo merges them. Notes for Momo (website /home/ text; S2, K5, K6) go as one message on her board, with the owner's OK.

## Change log

- 2.2 (8 Dec 2026): in force. Daniela's OK in chat on 8 Dec 2026, 09:17 Caracas. Sources: Daniela's rulings of 3 and 4 Dec 2026, and her decisions of 8 Dec 2026 (08:18–08:22 Caracas) in the decision artifact (https://claude.ai/artifact/SaTXdNqEqmqV5nsi8GgTD4): blocks 1–5 and 7 approved as proposed; P1–P9 all option A.
  - Links in both products, inside a sentence vs standing alone (N1, 6.3); their tap-area exception (N2, 5); Excel links keep Excel's underline (N21).
  - Website colour: section 2 chart contrast exceptions (N3, N4, 4.6); Grey and Muted uses (N5–N7); full tint list (N8, 4.3); shadows (N9, 5); footer text Muted, links Light (6.8).
  - Website sizes and parts: privacy headings 28/24 (N11); big figures 44/32 (N12); header logo and wordmark sizes (N13); bar, arrow and switch (N14); "Open Regatta" compact button (N15); phone tables (N16); home lists (N17); team photos navy, 264 px (N18); SVG favicon, ©, manifest, cream behind Thanks and 404 (N19); hover contrast note (N20); reveals per piece (6.21).
  - App: `--sig-tint` and dark `--track` (N10, 4.2a); risk text orange in dark (N23); Home wordmark 72/54 (N24); asset card rows (N25); ask box focus (N26); motion exceptions (N27); arrow, `--zebra`, danger hover in light (N28; dark hover Open ⚑); `--field` 55 % (N29); sign-in 380 kept as an exception (N30); native Office charts follow 4.4 (N22).
  - Process: captures light only on the website (11.8, 15); no app brand check until its PR merges (11.10); "BRAND:" rows stay on the task board (14.2). Held: the Protection text on the PR template and the "Owner files" workflow (website PRs #66, #67 still open).
  - Six fixes found while writing, in the same OK: section 13 row on dark alerts (risk text is orange); the hero hover named in 4.6; loader and caret named in 6.21; `--field` 55 % marked Legacy in the code, no website field on light; three website Legacy notes that were no longer true removed (cropped header viewBox, missing icons and manifest, favicon metadata); no date on the open dark danger hover.
- 2.1 (1 Dec 2026): in force. Daniela's OK in chat on 1 Dec 2026, 07:28 Caracas, after her rulings in the website clean-up artifact (https://claude.ai/artifact/5EymLDAwdDhhKc9faDzeLH). X1: four named tints of deep navy for the website's phone hero shade (4.3). X3: sizes inside the share image (section 8). Nothing else changes.
- 2.0 (30 Nov 2026): in force. Daniela's OK in chat on 30 Nov 2026, 18:29 Caracas, after the full review of ten sections (draft rounds 1 to 12 below). The two extra guards of P4 are confirmed. The repository copies, the brand check and CODEOWNERS follow by PR (section 16).
- 2.0 (draft round 12, 30 Nov 2026): review 10 (Process) ruled in the decision artifact, all recommended options — P1 who approves: Daniela's sessions and the whole website wait for her OK; other people's app PRs follow the guide, run the brand check and carry the line, and she reviews after the merge (D9 stays); P2 one master (the project doc), repository copies made from it, a short skill, a samples-only visual artifact; P3 the brand check runs by itself on every website PR and sits in the app's checks folder, result pasted; P4 CODEOWNERS in both repositories as a notice, no forced block (her comment: nobody must touch the guide — two extra guards written in); P5 proposals are "BRAND:" rows on the task board, not the question board; P6 a six-line PR checklist, the long list kept as the reviewer's reference; P7 clean-ups by area of the code, website first, seven PRs; P8 a version is in force from the day of her OK in chat. Guide-set items accepted without comment: D1 only the owner edits (the stop-and-propose rule added to sections 11 and 12); D2 version numbering (2.0 full review, then 2.1, 2.2…); D3 website rules (rule 7 added to the list; the repository's CLAUDE.md to name the guide and Momo's /home/ text). One row added to section 13. Process section closed. Full review complete.
- 2.0 (draft round 11, 30 Nov 2026): review 9 (Copy style) ruled in the decision artifact — K1 A page titles with a middle dot and the brand first, in both products ("Regatta · Privacy policy"); K2 B errors in at most two short sentences, what happened then what to do; K3 A empty states say what to do where the reader can act, and state missing data plainly where not, never internal words; K4 A "chat" everywhere, never "thread". K5 (contractions, quotes, spelling) and K6 (number wording) left to Momo, with the dates and empty values (S2). Guide-set items: D1 sentence case, capitals only by CSS — accepted, with how the Home Ask button looks left to Momo; D2 no technical text in errors; D3 the alert email from and signed "Regatta"; D4 today's dates and dashes shown for Momo; D5 website privacy contents list matches its headings — accepted without comment. 6.10, 6.16 and 6A Forms point to the new error and empty-state rules; five rows added to section 13. Copy style section closed.
- 2.0 (draft round 10, 30 Nov 2026): review 8 (Web and images) ruled in the decision artifact, all recommended options — W1 thanks and 404 stay noindex with no share tags; W2 the JSON-LD logo is the 512 cream icon; W3 website header mark written as rendered, 35 wide (30 on phones), correcting review 6's 30/26; W4 every website mark on the standard drawing (the header's cropped viewBox is Legacy); W5 team photos in colour as today (after seeing both options); W6 hero poster as today. Four guide-set items accepted without comment: D1 cream share image on home and privacy, with its alt text; D2 section backgrounds and orange as built; D3 thanks and 404 minimal; D4 the hero film never moves under reduced motion. Image rules added to section 10. Web and images section closed.
- 2.0 (draft round 9, 27 Nov 2026): review 7 (Exports) ruled in the decision artifact, all recommended options, no comments — E1 the one highlighted chart value is orange, gold is the second series; E2 cover and first-page mark as today (PowerPoint 22 mm top left, PDF 7 mm, Word header only); E3 inner pages top left as today, with the PowerPoint inner wordmark made larger (about 20 mm wide); E4 deck footer "Regatta · date · page n"; E5 Excel lockup picture 48 px; E6 Quiet is the only built-in PowerPoint design ("Regatta (mark)", "Generic" and "Regatta (shell)" removed). Six guide-set items shown with samples and accepted without comment: D1 no orange in the PDF (navy numbers and rules, gold bullets); D2 Word without orange, headings 15/13/12, header, footer and chart text 9 pt; D3 Excel wordmark as a picture; D4 book deck cover readable and table at 11 pt split over slides; D5 chart series order and one gridline grey; D6 "Regatta (shell)" retired. `#2E9E62` and `#C55A11` retired. Exports section closed.
- 2.0 (draft round 8, 27 Nov 2026): review 6 (Logo and app icons) ruled in the decision artifact, all recommended options, no comments — L2 mark sizes as rendered (app 92×66, 69×49 on phones and sign-in, 30×22, 40×29 idle card, 61×44 on small screens; web 30/26 header, 72/56 Thanks and 404; demo marks set when the demo is redone), 46×33 retired; L3 every app icon on a cream square, tab icons included; L4 full icon set (32, 64, 180, 192, 512) and a web manifest in both products; L5 website share image cream with mark and REGATTA; L6 the app uses the same share image; L7 no metadata in the SVG favicon. Eight guide-set items shown with captures and accepted without comment: D1 website home-screen icon (near-white sail on navy) → cream, three colours; D2 website wordmark .14/.12 → .06em; D3 app admin wordmark .14 → .06em; D4 theme-color (app cream / `#01060F`); D5 dark-theme navy rewrite removed (0 px change); D6 idle card on the standard sails; D7 "Regatta (shell)" PowerPoint design removed; D8 Excel wordmark as a picture. Logo section closed.
- 2.0 (draft round 7, edit of 27 Nov 2026): L1 (chat) the navy sail of the mark is always navy and never changes; the dark theme's SVG rewrite is Legacy.
- 2.0 (draft round 7, 27 Nov 2026): review 5 (Icons) ruled in the decision artifact, all recommended options — I11 off-scale icon sizes (13, 14, 17, 18) → 16, small dropdown chevrons 12; I12 one disclosure chevron, closed right, open down, 12 in text and 16 on cards; I13 SVG warning triangle for both the unsourced-sentence mark and the checker flag; I14 web table checks and X both 2.4, app drawings; I15 streaming caret as a CSS bar that blinks; I16 web demo steps with a drawn check and dot; I17 loader sizes 50/20/14 (22 removed), cream `.on-dark` variant removed, idle card on the standard sails. Seven guide-set changes shown with captures and accepted without comment: step ✓ ✕ → SVG; text `×` remove → SVG X 12; "←" and "↑" → chevron; web hero cue on the standard chevron; web demo clip and book on the app drawings; strokes 1.8/1.7 → 1.6 with round joins; one drawing per meaning. Icons section closed.
- 2.0 (draft round 6, 27 Nov 2026): review 4 (Shape and spacing) ruled — F1 card padding 16, gap 8, Home grid and view headers 24 at the sides on a computer (16 on phones); F2 selected-row bar 3 px, `--hl` (gold in dark) on thread and asset rows, asset rows 12 side padding; F3 chat bubble corners 10, padding 8 16; F4 Home grid 3 columns from 1100 (1180 retired), 900 kept as an exception for the open document panel; F5 44 px tap areas on touch that never overlap (menu rows 44 high on touch; halfway rule where controls cannot move); F6a corner legacy map; F6b spacing map extended (20, 26, 28 → 24; 30, 34, 40 → 32; 1 px only for hairline gaps; layout offsets exempt); F6c 380, 640/641, 660 → 600, sign-in and admin follow the app; F6d menus and popovers on `--shadow`, report sheet and idle card on the modal shadow, underlay listed; F6e lines 1 px, bars 3 px (tabs 1, alert rules 3, toast bar 3), panel-tab row adjusted; F6f website width wording (1200 incl. side padding) and privacy spacing; F6g layers: citation bar 3 added, thread options menu 120 → 70, nothing above 70. Shape and spacing section closed.
- 2.0 (draft round 5, 26 Nov 2026): review 3 (Type) ruled in chat — T1 big numbers Tenor Sans 36 (D7 changed: Playfair for the wordmark only); T2 record title 26, line height 1.3; T3 names in lists 17, counts 15; T4 Home ask box 19 on a computer, 17 on phones, Ask button no spacing; T5 website wordmark .06em, demo included; T6 weights 400 and 600 only (700 retired), text line height 1.6, tabular figures in answer tables; T7 PowerPoint tables 11 pt floor, more slides, wider columns; T8 all small items accepted (letter-spacing list, size legacy map, wordmark sizes in use, sign-in and admin pages on the font variables, no monospace face, unused font files dropped, website preloads, export fixes, export line spacing as built). Tabular figures noted as impossible in Tenor and Playfair, so display numbers are exempt. Type section closed.
- 2.0 (draft round 4, edit of 26 Nov 2026): website type scale now 8 steps, approved by Daniela on 25 Nov 2026 — 64 (40 phone) for the 404 and Thanks titles; 83 (40 phone) for the Home hero title, variable `--fs-hero-home`, PR #43 in `regatta-website`.
- 2.0 (draft round 4, 25 Nov 2026): review 2 (Colour) ruled in chat — C1 dark alerts: gold marks, cream text; C2 gold 3 px bar on document cards, cited rows and "What changed"; C3 no orange in exports (navy, gold bullets); C4 light lines follow the code (26 % / 15 %), dividers exempt from 3:1; C5 light green never as text; C6 selected: navy light, gold dark; C7 website sections as built, demo orange kept as an exception until Daniela redoes the demo, dot chart orange = chart highlight; C8 named tints only. Contrast navy on cream corrected to 10.3:1. `#F47A3D` retired. Colour section closed.
- 2.0 (draft round 3, 25 Nov 2026): review 1 (Components) ruled in chat — B1 compact button pill; B2 inline rename (field, Cancel left, Rename right); sign-in keeps its 7 px button with standard fields (seen with error and focus captures); X1 dialogs and menus on `--pop` in dark; X2 side panel shadow unchanged; X3 toast 5 s. Adds 6.22 flexible panels (rulings of 23 Nov) and 6.23 scrollbars (option 2 of 23 Nov; tables follow it, shade kept). SB1 dark scrollbar thumb `--ink2`. Components section closed.
- 2.0 (draft round 2, 25 Nov 2026): adds icons and symbols, states, links, navigation, tabs, tables, notices, dialogs, menus, tooltips, tags, avatars, empty states, lists, app charts, layers, contrast, app icons, copy style, images. Writes in rulings D1–D5, D7, D8, D10, D11 of 24 Nov.
- 2.0 (draft round 1, 24 Nov 2026): full audit of both repos; components, exports, examples, PR checklist, proposal process.
- 1.1 (22 Nov 2026): light sail forbidden everywhere; Austin's web rulings.
- 1.0 (18 Nov 2026): first guide.
