# Visual-First Design Portfolio Critique Framework

*Draft v1, December 18, 2026. Built for Ashwarya Subhluxmi (Head of Design, Marketplaces at Credit Karma; ADPList Top 50 UX Coach).*

---

## 0. Executive summary

Design is visual, so a portfolio review should start from **what the page looks like and how it moves**, not from scraped text. This framework reviews a portfolio the way a busy reviewer does:

1. **Capture it like a person sees it.** The companion script, `capture_portfolio.py`, opens the site in headless Chrome at desktop (1440×900) and mobile (390×844) sizes. It saves the first screen, a full-page image built by stitching viewport shots, strips of that image, desktop and mobile scroll-through videos, a motion contact sheet, and an `inventory.json` of visual and motion signals (fonts, media counts, animated GIFs, video, canvas, animation libraries, overflow, tap targets, JS errors). With `--crawl N` it also captures up to N linked case-study pages.
2. **Judge the first 5–30 seconds from the pictures.** Reviewers say they close most portfolios within about 30 seconds (Open Doors Careers: "the vast majority… I closed after a maximum of 30 seconds"). So the first-screen captures carry the most weight.
3. **Then read the case studies for substance**, using the strips and the crawled subpages.
4. **Score against the level the person is targeting.** Junior, mid, senior, staff/principal and leadership are judged on different things. The same site can be excellent for a senior IC and thin for a director.
5. **Check for the "AI-coded lookalike" problem.** Many designers now build portfolio sites with AI coding tools or site builders, and the results converge on the same layouts. The test is not "was a tool used?" but "does the site show decisions, craft and custom assets that could only belong to this person?"

The framework ends with a scoring sheet, a report template and a step-by-step workflow. Benchmarks: **John Bai** (bai.framer.website), **uxbyash.com**, and five leadership portfolios featured on Leadership Folios (Ben Roach, Bethany Heck, Buzz Usborne, Joel Califa, Emily Campbell).

---

## 1. What recruiters and hiring managers complain about

Sources: Open Doors Careers, "The 6 Mistakes I Saw Most in 150+ Portfolio Reviews" (shortlisted ~10 of 150+); Verified Insider, "8 Red Flags in Design Portfolios"; Tim Huff (LinkedIn), "Portfolio Red Flags: What I Actually Look for When Hiring UX Talent"; Superfiles, "Junior vs. Senior Portfolio 2026"; Mantlr, "The Death of the Design Portfolio: What Hiring Managers Actually Look At in 2026"; Designwhine, senior portfolios in the AI era; DesignPixil, "How to evaluate a designer portfolio"; Leadership Folios guide. Saved copies are in `research/`.

| # | Complaint | What it looks like visually | Where to check in the capture |
|---|---|---|---|
| 1 | **Weak first impression / lack of visual polish** | Off type scale, inconsistent spacing, clumsy mockups, blurry or stretched assets, "screenshots of the Figma canvas" | `desktop_atf.png`, `mobile_atf.png`, strips at 100% |
| 2 | **Template better than the work** | A slick site builder shell wrapped around weak, generic project screens; the frame outshines the content | Compare the shell (home) with the case-study pages |
| 3 | **Lookalike / cookie-cutter sites** | Same hero layout, same fonts, same card grid, persona "Sally", sticky-note photo, perfect double diamond (Superfiles: "Cookie Cutter Problem") | Home ATF plus contact sheet; compare against a set of peers |
| 4 | **Show-and-tell: screens with no story** | Galleries of UI with no problem, decision or outcome | Case-study strips |
| 5 | **Reams of text** | Long grey paragraphs, no visuals breaking them up, tiny type | Strips: measure text density |
| 6 | **Screen dumps and endless case studies** | 20+ thumbnails, very long pages, no curation | Full-page stitched image; page height in inventory |
| 7 | **Process theatre** | Double diamond diagrams, linear "empathize → define → ideate" steps presented as the story | Case-study strips |
| 8 | **No clarity on what *you* did** | "We" everywhere; solo-hero claims with no collaborators named | Case-study text in strips |
| 9 | **No outcome / no evidence of shipping** | Only concepts, redesigns of famous apps, no launched product, no metric | Case-study endings |
| 10 | **"Coming soon" / work in progress / portfolio as a link hub** | Placeholder cards, a homepage that is only a list of links to Behance/Dribbble/Drive | Home strips |
| 11 | **Broken links, missing passwords, slow or broken pages** | 404s, password walls with no password, blank images, JS errors | `inventory.json` (`httpStatus`, `jsErrors`), blank areas in strips |
| 12 | **Weak on mobile** | Horizontal scroll, tiny tap targets, broken layout | `mobile_*` files, `horizontalOverflow`, `smallTapTargets` |
| 13 | **No signal of how they use AI** (2025–26 expectation) | No mention of AI workflow, or AI used only as decoration | Case studies; also the site itself if AI-built |
| 14 | **Scope and title mismatch** | A "Lead/Staff" title with only execution-level work shown | Case studies vs. claimed level |
| 15 | **Not following the brief** | Wrong format, missing password, unrelated work | Submission context |

Hiring-side positives that recur: 3–5 deep case studies beat many shallow ones; business impact visible quickly; the person's own role stated; real constraints and trade-offs; evidence of shipping.

---

## 2. Level calibration matrix

Years of experience, famous employers and a polished brand are **weak proxies**. Reviewers consistently weight the *kind of problem solved, the decisions made, the scope owned and the outcomes* more than tenure or logos. Use the table to calibrate what "good" means for the target level.

| Dimension | Junior / early career | Mid-level | Senior | Staff / Principal | Manager → Director → VP/Head |
|---|---|---|---|---|---|
| **Core question** | Can you do solid craft and explain your thinking? | Can you own a feature end to end? | Can you own ambiguous problems and show impact? | Do you shape direction across teams and raise the bar for others? | What did you lead, and what changed because of you? |
| **Visual craft expected** | Clean, consistent, no obvious mistakes | Polished UI, good states | High craft, deliberate system | Craft plus systems thinking | The site itself is the craft proof; leaders are asked "can you still make things?" |
| **Story** | Problem → process → result is fine | Problem, options, decision | Decisions, trade-offs, constraints, messy reality | Framing the problem, alignment, influence | Lead with what you led: "I led a group of…" not "I designed…" |
| **Impact** | Usability outcomes OK; real users preferred | Feature metrics | Business and user metrics | Org-level or multi-team outcomes | Business outcomes and org outcomes (team growth, retention, promotions) |
| **Role clarity** | Honest about team projects | Own contribution clear | Own vs. team contribution clear | Influence beyond own team | Role labelled (manager / lead / IC); credit the team by name |
| **Scope shown** | A project | A feature or flow | A product area | Multiple teams / platforms | Scope in numbers on the first screen (people, disciplines, business lines, users) |
| **Typical red flags** | Bootcamp clones, speculative redesigns as main work | Long process write-ups | Execution-only stories, no metrics | No "multiplier" work, no "work before the work" | IC-style case studies; no thesis; no evidence of craft remaining |
| **Case study count** | 3–4 solid | 3–4 | 2–3 deep | 2–4 deep, incl. cross-team | Few; often organised by role or career arc |

**Leadership specifics** (Leadership Folios guide, revised December 2026):
- *True at every leadership level:* state scope as numbers on the first screen; lead every case study with what you led; end with a business outcome ("process numbers say you worked, outcome numbers say it mattered"); show you still make things; write the one sentence that says how you lead.
- *Manager:* half craft, half leadership, organisational problem first; label the role on each case study; leadership page, team size before/after, recommendations from former reports.
- *Director:* case studies become about the organisation (restructuring, design hubs, rituals, onboarding); scope explicit.
- *VP:* the unit changes from project to role; career arc; older work carries craft, recent roles carry scope.
- *Executive:* beliefs about how design should work, written for CEOs and boards.

---

## 3. Visual and motion craft rubric

Score each line **0–3**: 0 = missing/broken, 1 = weak, 2 = solid, 3 = distinctive. Judge from the images, video and contact sheet first; use `inventory.json` as supporting evidence only.

### 3.1 First impression (first screen, desktop and mobile)
- Can a stranger tell **who this is, what they do, and at what level** within ~5 seconds?
- Is there one clear focal point, or competing elements?
- Is the first screen visually memorable, or interchangeable with other portfolios?

### 3.2 Typography
- Consistent type scale and limited families (inventory lists `fonts.used`). A distinctive display face used with intent is a plus; many unrelated families is a minus.
- Readable body size and line length; hierarchy visible at a glance.
- No broken glyphs, fallback flashes or awkward wrapping (especially mobile).

### 3.3 Layout, spacing and grid
- Consistent margins, gutters and rhythm across sections.
- Alignment holds on mobile; no horizontal overflow (`horizontalOverflow`).
- Density suits the content: not a wall of text, not empty decoration.

### 3.4 Imagery and custom assets
- Are project visuals **sharp, real and specific** (product screens, prototypes, recordings)?
- Are there **custom-made** illustrations, GIFs, videos or interactions made for this person, or only stock/template art?
- Animated assets: GIFs/videos that demonstrate the work (inventory: `animatedImageFiles`, `networkMediaTypes`). They should play purposefully and not loop distractingly on reading pages.

### 3.5 Motion and interaction
Use the scroll videos and `contact_sheet.png`, plus `motion.hero_first_4s` and `motion.scroll_phase` (mean per-frame change; share of frames moving).
- **Purpose:** does motion reveal, guide or delight, or is it decoration that slows reading?
- **Quality:** smooth easing, no jank, no layout jumps, no content that stays invisible until scrolled.
- **Restraint:** entrance animations should not replay on every scroll; looping media should settle.
- **Load behaviour:** does the intro animation finish quickly? A slow or dark first paint hurts the first impression (see contact sheet "hero +0.3s").
- **Accessibility:** motion should respect reduced-motion preferences (not auto-detected by the script; check manually if relevant).

### 3.6 Originality vs. the "AI-coded lookalike" test
Look for **template fingerprints**: generic gradient hero, centered headline + two buttons, three-column feature cards, bento grids, identical testimonial carousels, default site-builder badges, stock icon sets, the same sans-serif everywhere.
Then look for **authorship signals**: a custom visual identity, bespoke assets (GIFs, illustrations, photography), an unusual but coherent structure, a personal voice or thesis, interactions designed around the content.
- Score 3: clearly authored; you would recognise it without the name.
- Score 2: tool-built but customised with real design decisions.
- Score 1: mostly template, lightly customised.
- Score 0: indistinguishable from AI/template output.
Note: being built with Framer, Webflow, Lovable or an AI coding tool is **not** itself a negative. John Bai's site is on Framer and uxbyash.com carries a Lovable signal in its inventory; both are distinctive. Judge the output, not the tool.

### 3.7 Scannability and information design
- Case-study cards state project + outcome, not just a title.
- Metrics are visible as visual elements (large numbers, charts), not buried in paragraphs.
- Navigation is obvious; case studies reachable in one click.

### 3.8 Mobile experience
- Mobile ATF communicates the same identity as desktop.
- No overflow, readable type, tap targets large enough (`smallTapTargets` count is a hint, not a verdict).
- Sticky elements (e.g. bottom CTA bars) help rather than cover content.

### 3.9 Technical hygiene
- Loads without errors (`jsErrors`), images not blank, no placeholder sections, no cookie banner covering content, no broken links, password provided if gated.

---

## 4. Content and substance rubric (from the strips and crawled pages)

Score 0–3 each.

1. **Positioning:** clear role, level and focus; a thesis sentence for senior+ and leaders.
2. **Curation:** 3–5 strong case studies; nothing "coming soon".
3. **Problem and context:** business goal, users, constraints.
4. **Decisions and trade-offs:** options considered, why this path, what was hard.
5. **Role and collaboration:** what *this person* did; collaborators credited.
6. **Outcome:** shipped evidence and specific metrics (business > process numbers).
7. **Reflection:** what they learned or would change.
8. **Level fit:** evidence matches the level claimed (see Section 2).
9. **AI fluency (2025–26):** where AI helped, where guardrails were set; for AI products, the states around the output.

---

## 5. Benchmark analysis (from the captures)

All captures are in `captures/`. Observations below come from viewing the ATF shots, stitched full pages, strips, contact sheets and inventories.

### 5.1 John Bai: bai.framer.website
Files: `captures/bai-framer-website/` (plus 4 crawled case studies in `pages/`).

**What the captures show**
- **Split layout on desktop:** a sticky left column (~390 px) holds his name, a one-line positioning statement ("Designer of some of your favorite products. Based in NYC, currently building SpaceX"), an About link, social icons and a vertical list of companies with logos, years and one-line descriptions (Cursor 2026, Plaid 2023, Brex 2022, VectorDAO 2021, Lyft 2019, Dropbox 2016, Carta…). The right side is a large media panel that changes as you scroll through companies.
- **Visual-first:** about 34% of the first desktop screen is media (`mediaAreaShare` 0.339). Each company block is tinted in that brand's colour (lavender for Plaid, charcoal for Brex, peach for VectorDAO, pink for Lyft, blue for Dropbox), and each shows product screenshots or recordings composed like small posters.
- **Custom motion assets:** the media panels are animated product demos/recordings. The contact sheet shows the right panel changing content as the page scrolls, so the homepage works like a reel of his work rather than a list of links.
- **Restrained type:** one family, Neue Montreal (Medium + Regular), with the name set small (H1 at 24 px). The design lets the work be the loudest thing.
- **Short homepage:** desktop page height 6,182 px; 274 words. Very scannable.
- **Case studies are compact and visual:** the four crawled pages (Plaid Passport, Expense automation, Receipts assistant, Plaid Rebrand) run ~1,900–3,250 px tall. Each opens with a short summary and pairs labelled "The problem" / "Our solution", followed by large composed screens on soft colour fields. They read as curated visual case studies rather than long process write-ups.
- **Mobile:** the sidebar stacks on top; name, statement and icons first, then the company list with logos. Clean, no overflow.
- **Built on Framer** (`generator: Framer`), with a "Made in Framer" badge visible, and a Framer promo bar fixed at the bottom of the desktop capture. It shows that a builder site can still feel authored.

**Why it works (against the rubric):** strong first impression, high visual density with real product work, custom motion, tight curation, and a layout nobody would mistake for a generic template. The company list doubles as credibility without being a logo wall.

**Possible critique points (for discussion, not defects):** little written outcome/impact on the homepage; case studies are brief, so depth of decision-making depends on conversation; the fixed Framer badge is a small distraction; a senior/lead reviewer looking for leadership scope won't find it here, which is fine for an IC craft portfolio.

### 5.2 Ashwarya: www.uxbyash.com
Files: `captures/www-uxbyash-com/`.

**What the captures show**
- **A designed intro:** the contact sheet shows a dark first frame ("ASHWARYASUBHLUXMI" faintly), then the name "ASHWARYA / SUBHLUXMI" in large display type (Krona One) with a black-and-white portrait, small product-logo stickers and the role line "Head of Design, Marketplaces at Credit Karma." It is a signature opening, clearly authored.
- **Leadership positioning up front:** scope statement (AI products that 140M+ members trust with their money; 12+ years; companies shown as logos), a clear thesis section, "I BUILD THE PICTURE, THE TEAM, AND THE PRODUCT. IN THAT ORDER.", and a "Featured in Leadership Folios" note.
- **Business outcomes as visuals:** large metric tiles ($1.26T, +300%, 2M+), each with a short caption and "See case study".
- **Case studies framed as leadership:** "AI Credit Karma…", "Redesigning Credit Karma's personal loans marketplace", with recommendations from leaders ("What leaders say") as social proof.
- **Dark, editorial art direction** with high-contrast sections, photography and phone mockups; distinct from template portfolios.
- **Motion:** hero first 4 s mean change 12.08 and scroll phase 10.66, the highest of the captured sites, reflecting the intro animation and scroll-triggered reveals. Lenis smooth scroll detected.
- **Mobile:** the name stacks above the portrait; Book intro / See writing buttons and a Builders Library button; metric cards stack vertically. No horizontal overflow.
- **Length:** desktop page 15,259 px; 7,966 words in the DOM. This is a long, content-rich homepage that also hosts writing.

**Why it works:** it satisfies the leadership checklist visually: scope in numbers, a thesis sentence, business outcomes, case studies written as things she led, recommendations, and proof she still makes things (the site and its motion).

**Possible critique points:** long page and high word count mean a skimming reviewer relies on the big type and metric tiles; the intro animation adds time before content is readable (check the first contact-sheet frames); six font family names appear in the inventory (Inter, Krona One, Portfolio Inter, Public Sans, Geist, Portfolio Public Sans), which is worth a consistency check even if several are aliases.

### 5.3 Leadership portfolios featured on Leadership Folios

| Site | Visual character (from captures) | Leadership signal |
|---|---|---|
| **benroachdesign.com** | Light, card-based homepage with a dark intro card and portrait; opens on four numbers (org 1→32, $1B+, 85M+, AI adoption 34%→100%); reading-time labels on case studies; isometric illustrations | Scope and outcomes as numbers on the first screen; decisions framed as "The temptation / My call" |
| **heckhouse.com** (Bethany Heck) | Typographic index: a cloud of linked titles in mixed colours and sizes, almost no imagery | Breadth of craft (type, brand, writing) plus leadership case studies; plain but unmistakably personal |
| **buzzusborne.com** | Minimal intro ("I help teams turn complex problems into simple, memorable & lovable products"), then large project images/videos and a GIF loop (60-frame GIF detected) | Craft-heavy grid with outcome captions; founded-and-sold product |
| **joelcalifa.com** | Text-led, serif typography (Freight family), career as a timeline with project cards | Career arc; leadership treated as its own case study |
| **emilycampbell.co** | Dark, atmospheric homepage with a one-line thesis and a generative line pattern | Organised by role; inline product fragments as proof |

**Pattern:** leadership portfolios are often *less* image-heavy than IC portfolios, and they win on positioning, scope, outcomes and voice. Craft shows in typography, restraint and the quality of the site itself, and in side projects. So the visual rubric should be weighted differently by level: for leaders, "distinctive and credible" matters more than "lots of visuals", while for IC craft roles visual richness and custom assets matter more.

### 5.4 Side-by-side inventory signals

| Signal | John Bai | uxbyash.com | Ben Roach | Heck | Buzz | Califa |
|---|---|---|---|---|---|---|
| Builder/framework detected | Framer | Lenis, Lovable | Next.js | none | GSAP, Lovable | none |
| Desktop page height (px) | 6,182 | 15,259 | 3,529 | 1,260 | 5,020 | 4,649 |
| Words in DOM | 274 | 7,966 | 389 | 157 | 214 | 427 |
| Media share of first screen | 0.339 | 0.568 | 0.091 | 0 | 0 | 0.016 |
| Hero motion (mean change, first 4 s) | 1.19 | 12.08 | 1.56 | 0.47 | 0.51 | 0.52 |
| Horizontal overflow (desktop/mobile) | none | none | none | none | none | none |
| JS errors | 0 | 0 | 0 | 0 | 0 | 0 |

These numbers are **signals, not scores**. Low media share can be a deliberate typographic choice (Heck, Califa); high motion can be a signature intro or distracting animation. Always confirm by looking.

---

## 6. Detecting "AI-coded lookalike" portfolios: checklist

Answer yes/no from the captures:
1. Does the first screen use a generic centered hero with a headline, subline and two buttons?
2. Are the fonts default choices (Inter/system sans only) with no typographic point of view?
3. Are there bento grids, gradient blobs, glassmorphism cards or icon-in-a-circle feature rows that appear on many AI-built sites?
4. Is the project imagery generic (stock mockups, device frames with placeholder screens)?
5. Is there any asset that was clearly made by hand for this person (custom GIF, illustration, photography, interaction)?
6. Does the structure follow the content, or a template?
7. Is there a personal thesis or voice?
8. Does the motion look like default library presets?

Interpretation: many "yes" answers on 1–4 and "no" on 5–7 suggest a lookalike. Say so constructively: the fix is authorship (custom assets, a point of view, content-specific layout), not avoiding tools.

---

## 7. Scoring sheet

| Area | Weight (IC craft roles) | Weight (Staff/Leadership) | Score 0–3 |
|---|---|---|---|
| First impression | 15% | 15% | |
| Typography, layout, spacing | 15% | 10% | |
| Imagery and custom assets | 15% | 5% | |
| Motion and interaction | 10% | 5% | |
| Originality (lookalike test) | 10% | 10% | |
| Scannability / info design | 10% | 10% | |
| Mobile and technical hygiene | 5% | 5% | |
| Positioning and level fit | 5% | 15% | |
| Case-study substance (decisions, role, outcome) | 15% | 15% | |
| Scope, leadership and outcomes | 0% | 10% | |
| **Total** | 100% | 100% | |

Convert: weighted score out of 3 → percentage. Suggested bands: 85%+ standout; 70–84% strong, minor fixes; 50–69% promising, structural fixes; below 50% needs a rebuild of positioning or craft.

Automatic caps: broken site, missing password, or placeholder/"coming soon" case studies cap the total at 60% until fixed.

---

## 8. Step-by-step critique workflow

1. **Set context.** Target role and level, and any brief the person was given.
2. **Capture.**
   ```bash
   python3 /workspace/portfolio-critique/capture_portfolio.py https://example.com --out /workspace/portfolio-critique/captures --crawl 4
   ```
   Options: `--no-video` (stills only), `--max-strips N`, `--crawl N` (linked case-study pages, stills + inventory).
3. **Five-second test.** Open `desktop_atf.png` and `mobile_atf.png`. Write down what you understood about the person before reading.
4. **Motion pass.** Watch `scroll_desktop.mp4` and `scroll_mobile.mp4`; scan `contact_sheet.png` for load behaviour, reveals, loops and jank.
5. **Full-page pass.** Read `desktop_stitched.png` / `mobile_stitched.png` through `strips/`. Note curation, density, case-study framing, metrics.
6. **Case-study pass.** Review `pages/*/` captures for problem, decisions, role, outcome.
7. **Inventory pass.** Check `inventory.json` for fonts, media, animated images, overflow, tap targets, errors. Use it to confirm, not to replace, what you saw.
8. **Lookalike test.** Section 6.
9. **Score** with Section 7 using the weights for the target level.
10. **Write the report** (template below): lead with strengths, then the 3–5 highest-impact changes, each tied to a screenshot.

### Report template
```
Portfolio: <url>      Target level: <level>      Reviewed: <date>

First impression (5 seconds): <what the first screen communicates>
Overall score: <x%> (<band>)

What's working
- <strength> (evidence: <file>)

Top changes, in priority order
1. <issue> → <specific fix> (evidence: <file>)
2. ...

Level calibration: <does the evidence match the target level? what's missing?>
Originality: <lookalike test result>
Mobile: <notes>

Benchmarks to look at: John Bai (bai.framer.website) for visual, custom-motion IC portfolios; uxbyash.com for leadership positioning.
```

---

## 9. Capture tool notes and caveats

- **Outputs per site:** `desktop_atf.png`, `mobile_atf.png`, `desktop_full.png`, `mobile_full.png` (native), `desktop_stitched.png`, `mobile_stitched.png` (stitched; preferred), `strips/`, `scroll_desktop.mp4`, `scroll_mobile.mp4`, `contact_sheet.png`, `frames/`, `inventory.json`, `pages/` (with `--crawl`).
- **Why stitching:** Chromium's native full-page screenshot rendered `<video>` elements blank or washed out on bai.framer.website, so full pages are built from viewport shots taken while wheel-scrolling; fixed/sticky elements are hidden after the first tile to avoid repeats. `fullPageSource` in the inventory says which method was used.
- **Smooth-scroll and lazy media:** sites using Lenis (uxbyash.com) did not respond reliably to programmatic scrolling, so warming lazy media and stitching use real wheel events.
- **Shadow DOM:** uxbyash.com renders inside shadow roots; the inventory scripts traverse them.
- **Headless rendering** can differ from a real browser (video codecs, GPU effects, WebGL). If a capture looks wrong, check the video or re-capture before criticising.
- **Hover and click interactions** are not systematically recorded; review manually if interaction design matters.
- **Motion metrics** are coarse pixel-change measures; they flag where to look, they do not judge quality.
- **Crawl metadata:** on the crawled Bai subpages the `<title>` read "Expense Automation" for several pages; rely on the visible headings in the screenshots.
- **Small tap target counts** include inline links and icon buttons; treat as a hint.
