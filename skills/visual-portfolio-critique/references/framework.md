# Visual-First Design Portfolio Critique Framework

*Draft v2, December 23, 2026 (v1: December 18, 2026; v2 adds a 1–10 scale, strict visual-craft checks, and crawl link prioritisation). Built for Ashwarya Subhluxmi (Head of Design, Marketplaces at Credit Karma; ADPList Top 50 UX Coach).*

---

## 0. Executive summary

Design is visual, so a portfolio review should start from **what the page looks like and how it moves**, not from scraped text. This framework reviews a portfolio the way a busy reviewer does:

1. **Capture it like a person sees it.** The companion script, `capture_portfolio.py`, opens the site in headless Chrome at desktop (1440×900) and mobile (390×844) sizes. It saves the first screen, a full-page image built by stitching viewport shots, strips of that image, desktop and mobile scroll-through videos, a motion contact sheet, and an `inventory.json` of visual and motion signals (fonts, media counts, animated GIFs, video, canvas, animation libraries, overflow, tap targets, JS errors). With `--crawl N` it also captures up to N linked case-study pages.
2. **Judge the first 5–30 seconds from the pictures.** Reviewers say they close most portfolios within about 30 seconds (Open Doors Careers: "the vast majority… I closed after a maximum of 30 seconds"). So the first-screen captures carry the most weight.
3. **Then read the case studies for substance**, using the strips and the crawled subpages.
4. **Score against the level the person is targeting.** Junior, mid, senior, staff/principal and leadership are judged on different things. The same site can be excellent for a senior IC and thin for a director.
5. **Check for the "AI-coded lookalike" problem.** Many designers now build portfolio sites with AI coding tools or site builders, and the results converge on the same layouts. The test is not "was a tool used?" but "does the site show decisions, craft and custom assets that could only belong to this person?"

Scores are **out of 10 (1–10 scale)**, and visual craft is judged strictly: decent copy or clean tech hygiene never lifts a score on visuals. The framework ends with a scoring sheet, a report template and a step-by-step workflow. Benchmarks: **John Bai** (bai.framer.website), **uxbyash.com**, and five leadership portfolios featured on Leadership Folios (Ben Roach, Bethany Heck, Buzz Usborne, Joel Califa, Emily Campbell).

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
| 16 | **Gimmick stacking and AI-flavoured decoration** | Glassmorphic cards, floating AI chat orb, shadow/music toggles, tilted Polaroids, gradient blobs, badge pills all at once, with no shared art direction; reads as "no thought put in" | `desktop_atf.png`, `contact_sheet.png`, Section 3.10 |
| 17 | **Inconsistent shadows, lighting and spacing** | A warm brown halo behind one photo while other cards cast cool grey shadows; heavy, muddy drop shadows colliding; decorative sunbeam or window-blind overlays; a large awkward gap between a heading and its body copy | `desktop_atf.png`, `mobile_atf.png`, strips at 100% |
| 18 | **Heavy, unoptimised media** | Multi-megabyte animated GIFs where muted looping MP4/WebM or WebP would do; slow load that hurts the first impression | `inventory.json` (`animatedImageFiles[].bytes`) |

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

Score each line on a **1–10 scale** (half points allowed). Judge from the images, video and contact sheet first; use `inventory.json` as supporting evidence only.

**Per-line anchors**

| Score | Meaning |
|---|---|
| 9–10 | Distinctive and coherent. You would recognise it without the name, and nothing on the page fights the rest. |
| 7–8.5 | Solid, deliberate craft. Minor inconsistencies only. |
| 5–6.5 | Competent but generic, or good ideas undermined by visible craft flaws (clashing shadows, awkward spacing, stacked gimmicks). |
| 3–4.5 | Weak. Several visible craft problems, or reads as unconsidered, template or AI-generated. |
| 1–2.5 | Broken, missing or actively harmful to the impression. |

**Visual-craft anchors (never inflate).** The visual lines are First impression, Typography/layout/spacing, Imagery and custom assets, Motion and interaction, and Originality. Score them from what the pictures show, not from how good the copy, case studies or technical hygiene are.
- A decent case-study write-up, clean fonts, 0 JS errors, fast load and no overflow **do not raise any visual line**. They are scored in their own lines (Case-study substance, Mobile and technical hygiene).
- Any one of these visible on the first screen caps that line at **5.5**: clashing shadow hues or directions (Section 3.10), an awkward heading-to-body gap, or three or more uncoordinated decorative flourishes.
- Two or more of those on the first screen cap **First impression at 4.5**.
- **Overall guard:** the overall score may not exceed the weighted average of the visual lines plus **1.5**. A site with strong substance and weak visuals lands in the 5–6.9 band, not the 8s.
- Do not default to the middle. If a reviewer cannot name what is distinctive, the line is 6 or lower.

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
- **Heading-to-body spacing and vertical rhythm:** inspect the desktop and mobile first screens for awkward vertical gaps between the heading, any animated or cycling subline/slot, the body copy and the cards below it. Gaps should follow a visible spacing scale; a heading floating far above its paragraph, or body copy pushed down by an oversized animated slot, is a defect (Section 3.10).

### 3.4 Imagery and custom assets
- Are project visuals **sharp, real and specific** (product screens, prototypes, recordings)?
- Are there **custom-made** illustrations, GIFs, videos or interactions made for this person, or only stock/template art?
- Animated assets: GIFs/videos that demonstrate the work (inventory: `animatedImageFiles`, `networkMediaTypes`). They should play purposefully and not loop distractingly on reading pages.
- **Shadow and lighting on imagery:** photos, mockups and cards should share one light direction and shadow hue (Section 3.10).
- **Media weight:** flag animated GIFs over about 5 MB (over 10 MB is severe) and pages shipping tens of MB of GIFs. Convert to muted, looping, autoplaying MP4/WebM (or animated WebP). Check `animatedImageFiles[].bytes` and `frames` in the inventory.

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
- Score 8.5–10: clearly authored; you would recognise it without the name; decoration is coordinated by one art direction.
- Score 6.5–8: tool-built but customised with real design decisions; at most one minor tell.
- Score 4.5–6: mostly template or lightly customised, or authored pieces (custom mascot, personal voice) buried under uncoordinated stacked flourishes (Section 3.10).
- Score 1–4: indistinguishable from AI/template output, or a pile of default effects with no point of view.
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

### 3.10 Strict visual-craft and AI-gimmick checks

Run these on `desktop_atf.png`, `mobile_atf.png`, the strips and the contact sheet, zoomed to 100%. They feed the visual lines in Section 3 and the lookalike checklist in Section 6.

1. **Shadow and lighting consistency.** Compare every element that casts a shadow (cards, photos, buttons, mascots, device frames).
   - Do shadow **hues** match? Flag a warm brown halo behind one photo while other cards cast neutral or cool grey shadows.
   - Do shadow **directions** and **blur radii** match? Flag mixed offsets, or one element lit from the left and another from below.
   - Are shadows heavy, muddy or colliding across neighbouring cards or text?
   - Are there decorative overlays such as sunbeams, diagonal light, window-blind shadows or a "shadows" toggle that add noise without supporting the content?
   - Rule of thumb: one light source, one shadow hue family, a short list of elevation levels.
2. **Heading-to-body spacing and vertical rhythm.** Measure the gap between the heading, any animated or cycling subline/slot, the body text and the first cards, on desktop and mobile. Flag gaps visibly larger than the other gaps on the page, headings detached from their paragraphs, and animated slots that reserve empty space.
3. **Stacked AI-generated visual flourishes.** Count the decorative devices on the first screen: glassmorphic cards, floating AI chat orbs, decorative shadow or music toggles, tilted Polaroids or sticker photos, gradient blobs or blurs, badge pills, walking mascots, cursor effects. One or two coordinated devices can be authored. Three or more without a shared art direction read as "no thought put in" and are penalised in First impression, Imagery and Originality.
4. **Technical hygiene does not rescue weak visual judgment.** 0 JS errors, a clean font stack, a fast load and no overflow are baseline expectations. Score them only in Mobile and technical hygiene.
5. **Media bloat.** Flag animated GIFs over about 5 MB (severe above 10 MB) and recommend muted looping MP4/WebM. Note the total weight of animated images.
6. **Floating UI collisions.** Check that fixed elements (chat orbs, toggles, cookie bars) do not overlap content on the mobile first screen.

---

## 4. Content and substance rubric (from the strips and crawled pages)

Score 1–10 each, using the same anchors as Section 3. Substance can be strong while visuals are weak; score them independently.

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

9. **Shadow and lighting:** do shadow hues, directions or blur radii differ between elements (for example a brown halo behind a photo but grey card shadows), or are shadows heavy, muddy or colliding? Is there a decorative sunbeam/blind overlay? (Section 3.10)
10. **Spacing rhythm:** is there an awkward vertical gap between a heading, its animated subline or slot, and the body copy, on desktop or mobile?
11. **Stacked flourishes:** are three or more uncoordinated devices combined (glassmorphic cards, floating AI orb, shadow/music toggles, tilted Polaroid, gradient blobs, badge pills, mascot) without one art direction?
12. **Polish by effects:** does the page look "polished by effects" (blurs, glows, glass, toggles) rather than by type, layout, spacing and content-specific visuals?
13. **Media weight:** are there multi-MB animated GIFs that should be MP4/WebM?

A yes on 9, 10 or 11 caps Originality at 5.5, even when 5–7 are also "yes": authored pieces buried in stacked decoration still read as unconsidered and AI-assisted. Technical hygiene never offsets 9–12.

Interpretation: many "yes" answers on 1–4 and 9–12 and "no" on 5–7 suggest a lookalike. Say so constructively: the fix is authorship (custom assets, a point of view, content-specific layout), not avoiding tools.

---

## 7. Scoring sheet

Score every area **1–10** (half points allowed) using the anchors in Section 3. The overall score is the weighted average, reported as **x.x / 10**.

| Area | Weight (IC craft roles) | Weight (Staff/Leadership) | Score 1–10 |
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
| **Overall** | 100% | 100% | **x.x / 10** |

**Calculation:** overall = sum(weight × score). Example (IC weights): 4.5, 4.5, 4.5, 5.5, 4.0, 7.5, 5.5, 5.5, 7.5 gives **5.4 / 10**.

**Score bands**

| Overall | Band | Meaning |
|---|---|---|
| 8.5–10.0 | Standout | Distinctive, coherent craft and strong substance. Minimal edits. |
| 7.0–8.4 | Strong, minor fixes | Solid visuals and substance; a few targeted fixes. |
| 5.0–6.9 | Promising substance, structural fixes needed | Good thinking, but visual craft or narrative needs structural work. |
| Below 5.0 | Needs a rebuild | Rebuild visual craft or positioning before applying widely. |

**Never inflate visual craft:**
- Visual lines (First impression, Typography/layout/spacing, Imagery, Motion, Originality) are scored from the images only. Good copy, good case studies, a clean font stack, 0 JS errors and a fast load do not lift them.
- Apply the line caps and the overall guard from Section 3 (any one first-screen defect from Section 3.10 caps that line at 5.5; two cap First impression at 4.5; overall may not exceed the weighted visual-line average plus 1.5).
- When unsure between two scores on a visual line, choose the lower and cite the screenshot.

**Automatic caps:** a broken site, a missing password, or placeholder/"coming soon" case studies cap the overall at **6.0 / 10** until fixed.

**Worked calibration (IC weights, December 2026 recalibration of one senior-IC portfolio):** case-study substance and scannability were genuinely strong (7.5 and 7.5), but the first screen had a warm brown halo behind a tilted Polaroid, heavy diagonal grey card shadows, a sunbeam overlay, a large heading-to-body gap and stacked glass cards, a floating AI orb, toggles and a mascot. Visual lines scored 4.0–5.5 and the overall was **5.4 / 10**, not 7.5. Passing hygiene (0 JS errors, clean font) did not rescue it.

---

## 8. Step-by-step critique workflow

1. **Set context.** Target role and level, and any brief the person was given.
2. **Capture.**
   ```bash
   python3 /workspace/portfolio-critique/capture_portfolio.py https://example.com --out /workspace/portfolio-critique/captures --crawl 4
   ```
   Options: `--no-video` (stills only), `--max-strips N`, `--crawl N` (up to N linked pages, stills + inventory; case-study URLs such as `/work/`, `/case-stud`, `/project`, `/portfolio/` are picked first, generic nav/listing pages such as `/works`, `/apps`, `/games`, `/experiments`, `/about`, `/blog`, `/resume` only as a fallback; chosen paths are saved as `crawlSelection` in `inventory.json`).
3. **Five-second test.** Open `desktop_atf.png` and `mobile_atf.png`. Write down what you understood about the person before reading.
4. **Motion pass.** Watch `scroll_desktop.mp4` and `scroll_mobile.mp4`; scan `contact_sheet.png` for load behaviour, reveals, loops and jank.
5. **Full-page pass.** Read `desktop_stitched.png` / `mobile_stitched.png` through `strips/`. Note curation, density, case-study framing, metrics.
6. **Case-study pass.** Review `pages/*/` captures for problem, decisions, role, outcome.
7. **Inventory pass.** Check `inventory.json` for fonts, media, animated images, overflow, tap targets, errors. Use it to confirm, not to replace, what you saw.
8. **Strict visual-craft pass.** Section 3.10: shadow hue/direction/blur consistency, heading-to-body spacing on desktop and mobile, count of stacked flourishes, GIF weight.
9. **Lookalike test.** Section 6 (items 1–13).
10. **Score** with Section 7 using the weights for the target level, 1–10 per area, then check the caps and the overall guard.
11. **Write the report** (template below): lead with strengths, then the 3–5 highest-impact changes, each tied to a screenshot.

### Report template
```
Portfolio: <url>      Target level: <level>      Reviewed: <date>

First impression (5 seconds): <what the first screen communicates>
Overall score: <x.x / 10> (<band>)
Scores by area (1–10): <first impression, type/layout/spacing, imagery, motion, originality, scannability, mobile/hygiene, positioning, substance>

What's working
- <strength> (evidence: <file>)

Top changes, in priority order
1. <issue> → <specific fix> (evidence: <file>)
2. ...

Level calibration: <does the evidence match the target level? what's missing?>
Originality: <lookalike test result, including shadow/spacing/stacked-flourish findings>
Visual-craft notes: <shadow consistency, heading-to-body spacing, stacked flourishes, media weight>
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
- **Crawl link priority:** `--crawl N` ranks internal links before capturing: case-study patterns first, other deep project paths next, other single pages after, generic nav/listing pages last. The first 200 unique internal paths of the home page are considered. If a site hides case studies behind JavaScript navigation, pass the case-study URLs directly.
- **GIF weight:** `animatedImageFiles[].bytes` is the size of the downloaded body; use it for the media-bloat check.
- **Small tap target counts** include inline links and icon buttons; treat as a hint.
