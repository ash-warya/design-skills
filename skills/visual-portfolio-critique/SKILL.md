---
name: visual-portfolio-critique
description: Use this when critiquing or auditing a design portfolio website using visual screenshots, scroll-through motion video, and level-calibrated design hiring criteria.
---

# Visual-First Design Portfolio Critique

Evaluate a design portfolio the way a busy design recruiter or hiring manager actually does: by **looking at the visuals and motion first**, then reading case studies for substance, calibrated to the candidate's target level. Never critique a design portfolio from scraped text alone.

Full research, recruiter red flags, level-calibration matrix, benchmark teardowns, strict visual-craft checks (Section 3.10), and the 1–10 scoring sheet live in `references/framework.md`. The visual-and-motion capture script lives in `scripts/capture_portfolio.py`.

## Prerequisites
- Python 3 with `playwright` and `Pillow`, headless Chromium (`/usr/bin/google-chrome` or Playwright Chromium), and `ffmpeg` on `PATH`.
- Target portfolio URL and target role/level (Junior, Mid, Senior IC, Staff/Principal, or Design Leadership). If the level is not stated, infer it from the site and note the assumption.

## Step 1: Capture visuals, motion, and case studies
Run the bundled capture script from the skill directory:

```bash
python3 scripts/capture_portfolio.py <portfolio-url> --out ./captures --crawl 4
```

What this produces per site:
- `desktop_atf.png` (1440×900) and `mobile_atf.png` (390×844) — first-screen captures.
- `desktop_stitched.png` and `mobile_stitched.png` — viewport-stitched full-page captures (handles `<video>`, smooth-scroll libraries like Lenis, and lazy-loaded media cleanly), plus vertical `strips/` for close inspection.
- `scroll_desktop.mp4` and `scroll_mobile.mp4` — smooth scroll-through recordings capturing hero load animations, transitions, and looping media.
- `contact_sheet.png` — labeled keyframe grid across hero load (0–4s) and scroll phases.
- `inventory.json` — technical and visual signals (fonts, media share above the fold, animated GIFs/videos/canvases, overflow, JS errors, tap targets, generator/framework hints).
- `pages/*/` — crawled case-study captures (stills + inventory).

Link selection: `--crawl N` now prioritises case-study URLs (`/work/`, `/case-stud`, `/project`, `/portfolio/`) and deeper project paths over generic nav/listing pages (`/works`, `/apps`, `/games`, `/experiments`, `/about`, `/blog`, `/resume`), which are used only as a fallback. The chosen paths are saved as `crawlSelection` in `inventory.json`.

Options: `--no-video` for stills only, `--max-strips N` to limit strip count, `--crawl N` to adjust linked case studies.

## Step 2: Five-second visual test
Open `desktop_atf.png` and `mobile_atf.png` with an image-reading tool. Before reading body copy, record:
- Who is this person, what level are they, and what domain do they work in?
- Does the first screen feel authored and crafted, or generic?
- Is there any visual clutter, overlapping UI, or broken layout?
- Strict visual-craft glance (details in Step 5): do shadows share one hue, direction and softness? Is the gap between heading, subline/animated slot and body copy even? How many decorative flourishes are stacked?

## Step 3: Motion and interaction review
Inspect `contact_sheet.png` and review `scroll_desktop.mp4` / `scroll_mobile.mp4` (using a video-review subagent when available):
- Does hero motion earn its delay, or block readable content?
- Are product demos, GIFs, or micro-interactions custom-made and purposeful, or default template presets?
- Check for scroll jank, washed-out videos, or distracting loops.

## Step 4: Full-page and case-study inspection
Inspect `strips/` from `desktop_stitched.png` / `mobile_stitched.png` and the crawled `pages/*/` screenshots:
- **Curation & scannability:** Can a reviewer grasp the top 3–4 projects and outcomes in under 2 minutes?
- **Substance:** Problem framing, role clarity ("I" vs. "we"), real trade-offs/decisions, and credible business/user outcomes.
- **Trust & metric integrity:** Flag conflicting metrics, unmeasured activity counts dressed up as impact, copy-pasted template reflections, mismatched read times, or dead/password-walled links without context.
- **Technical hygiene:** Confirm against `inventory.json` (horizontal overflow, mobile overlaps, JS errors, font bloat). Treat inventory numbers as signals to verify visually, never as standalone scores.

## Step 5: Originality ("AI-coded lookalike") check
Evaluate from the visuals—judge the **output**, not the tool. Zoom to 100% on the first screens and run the strict visual-craft checks from framework Section 3.10:
- Generic centered hero + subline + two CTA buttons?
- Default unstyled sans-serif with no typographic point of view?
- Stock bento grids, gradient blobs, glassmorphism cards, or placeholder device frames?
- Any custom-made visual asset (bespoke GIF/demo, illustration, editorial art direction, signature interaction) that could only belong to this designer?
- **Shadow and lighting consistency:** do shadow hues, directions and blur radii match across elements? Flag a warm brown halo behind a photo next to cool grey card shadows, heavy or muddy drop shadows colliding across cards, and decorative sunbeam or window-blind shadow overlays or "shadows" toggles.
- **Heading-to-body spacing and vertical rhythm:** on desktop and mobile first screens, flag awkward vertical gaps between the heading, any animated/cycling subline or slot, the body copy and the cards.
- **Stacked AI-generated flourishes:** penalise combining uncoordinated gimmicks (glassmorphic cards, floating AI chat orbs, decorative shadow/music toggles, tilted Polaroids, gradient blobs, badge pills, walking mascots) without one art direction. Passing technical hygiene (0 JS errors, clean font) does NOT rescue weak visual judgment.
- **Media bloat:** flag animated GIFs over about 5 MB (severe over 10 MB) from `animatedImageFiles` in the inventory; recommend muted looping MP4/WebM.

## Step 6: Calibrate by level and score
Score every area on a **1–10 scale** and report the weighted overall as **x.x / 10** using the rubric, anchors, level weights and bands in `references/framework.md` (Sections 3 and 7):
- **IC craft roles** weight visual craft, imagery/custom assets, motion, and case-study decisions highest.
- **Staff & Design Leadership roles** weight positioning, org/business scope, outcomes, and narrative authority highest—craft shows through typography, restraint, and taste rather than sheer image volume.
- **Bands:** 8.5–10.0 Standout; 7.0–8.4 Strong, minor fixes; 5.0–6.9 Promising substance, structural visual or narrative fixes needed; below 5.0 Needs a rebuild of visual craft or positioning.
- **Never inflate visual craft:** score First impression, Typography/layout/spacing, Imagery, Motion and Originality from the pictures only. Good copy, solid case studies, clean fonts, 0 JS errors or fast load do not raise them. One first-screen defect (clashing shadows, awkward heading-to-body gap, three or more uncoordinated flourishes) caps that line at 5.5; two cap First impression at 4.5; the overall may not exceed the weighted visual-line average plus 1.5. When unsure, take the lower score.
- Apply automatic caps (max 6.0 / 10) for broken sites, missing passwords with no preview, or placeholder/"coming soon" case studies.

## Step 7: Deliver the critique
Structure feedback so the designer (or mentor) can act on it immediately:
1. **First impression (5-second test)** and overall score out of 10 (x.x / 10) with its band, plus the 1–10 score per area.
2. **What's working** (2–4 specific strengths tied to exact screenshots).
3. **Top 3–5 changes in priority order** (issue → concrete fix → screenshot evidence).
4. **Level calibration & originality check** (where they read vs. where they're aiming; lookalike check, including shadow, spacing and stacked-flourish findings, and what the design resembles).
5. **Mobile & hygiene notes**, plus 1–2 relevant benchmark references from `references/framework.md`.
