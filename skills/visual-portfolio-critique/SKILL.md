---
name: visual-portfolio-critique
description: Use this when critiquing or auditing a design portfolio website using visual screenshots, scroll-through motion video, and level-calibrated design hiring criteria.
---

# Visual-First Design Portfolio Critique

Evaluate a design portfolio the way a busy design recruiter or hiring manager actually does: by **looking at the visuals and motion first**, then reading case studies for substance, calibrated to the candidate's target level. Never critique a design portfolio from scraped text alone.

Full research, recruiter red flags, level-calibration matrix, benchmark teardowns, and scoring weights live in `references/framework.md`. The visual-and-motion capture script lives in `scripts/capture_portfolio.py`.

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

Options: `--no-video` for stills only, `--max-strips N` to limit strip count, `--crawl N` to adjust linked case studies.

## Step 2: Five-second visual test
Open `desktop_atf.png` and `mobile_atf.png` with an image-reading tool. Before reading body copy, record:
- Who is this person, what level are they, and what domain do they work in?
- Does the first screen feel authored and crafted, or generic?
- Is there any visual clutter, overlapping UI, or broken layout?

## Step 3: Motion and interaction review
Inspect `contact_sheet.png` and review `scroll_desktop.mp4` / `scroll_mobile.mp4` (using a video-review model when available):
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
Evaluate from the visuals—judge the **output**, not the tool:
- Generic centered hero + subline + two CTA buttons?
- Default unstyled sans-serif with no typographic point of view?
- Stock bento grids, gradient blobs, glassmorphism cards, or placeholder device frames?
- Any custom-made visual asset (bespoke GIF/demo, illustration, editorial art direction, signature interaction) that could only belong to this designer?

## Step 6: Calibrate by level and score
Use the rubric and level weights in `references/framework.md` (Section 7):
- **IC craft roles** weight visual craft, imagery/custom assets, motion, and case-study decisions highest.
- **Staff & Design Leadership roles** weight positioning, org/business scope, outcomes, and narrative authority highest—craft shows through typography, restraint, and taste rather than sheer image volume.
- Apply automatic caps (max 60%) for broken sites, missing passwords with no preview, or placeholder/"coming soon" case studies.

## Step 7: Deliver the critique
Structure feedback so the designer (or mentor) can act on it immediately:
1. **First impression (5-second test)** and overall score/band.
2. **What's working** (2–4 specific strengths tied to exact screenshots).
3. **Top 3–5 changes in priority order** (issue → concrete fix → screenshot evidence).
4. **Level calibration & originality check** (where they read vs. where they're aiming; lookalike check).
5. **Mobile & hygiene notes**, plus 1–2 relevant benchmark references from `references/framework.md`.
