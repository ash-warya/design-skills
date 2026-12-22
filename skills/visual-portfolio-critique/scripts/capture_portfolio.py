#!/usr/bin/env python3
"""
capture_portfolio.py - visual + motion capture for design-portfolio critique.

Given a URL (homepage or case study), produces:
  desktop_atf.png / mobile_atf.png          above-the-fold screenshots (desktop 1440x900, mobile 390x844 @2x)
  desktop_full.png / mobile_full.png        full-page screenshots (lazy media warmed by scrolling first)
  strips/desktop_strip_XX.png               full page sliced into readable, labeled vertical strips
  strips/mobile_strip_XX.png
  scroll_desktop.mp4 / scroll_mobile.mp4    scroll-through video incl. hero load, smooth scroll, hovers
  contact_sheet.png                         labeled grid: hero frames at ~0.3/1/2/3.5s + evenly spaced scroll frames
  inventory.json                            visual/motion signal inventory

Usage:
  python3 capture_portfolio.py https://example.com [--out DIR] [--max-strips 16] [--no-video]
"""
import argparse, json, math, os, re, shutil, subprocess, sys, time
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

CHROME = "/usr/bin/google-chrome"
DESKTOP = {"width": 1440, "height": 900}
MOBILE = {"width": 390, "height": 844}
MOBILE_UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
             "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
MAX_PAGE_PX = 40000  # guard against infinite-scroll pages


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("command failed: %s\n%s" % (" ".join(map(str, cmd)), r.stderr[-2000:]))
    return r


def ffprobe_duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=nw=1:nk=1", str(path)])
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def slug(url):
    p = urlparse(url)
    s = (p.netloc + p.path).strip("/")
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "site"


def font(size):
    for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def launch(p):
    return p.chromium.launch(executable_path=CHROME, headless=True,
                             args=["--autoplay-policy=no-user-gesture-required",
                                   "--disable-blink-features=AutomationControlled"])


def ctx_kwargs(vp, mobile):
    kw = dict(viewport=vp, device_scale_factor=2 if mobile else 1)
    if mobile:
        kw.update(is_mobile=True, has_touch=True, user_agent=MOBILE_UA)
    return kw


def attach_media_tracker(page):
    types, bodies = {}, []
    def on_resp(r):
        try:
            ct = (r.headers.get("content-type") or "").split(";")[0].strip().lower()
            if ct.startswith("image/") or ct.startswith("video/"):
                types[r.url] = ct
                if ct in ("image/gif", "image/webp", "image/avif", "image/png", "image/apng"):
                    bodies.append((r.url, ct, r))
        except Exception:
            pass
    page.on("response", on_resp)
    return types, bodies


def animated_images(bodies):
    """Detect multi-frame GIF/WebP/APNG/AVIF responses (custom animated assets)."""
    import io
    found = []
    seen = set()
    for url, ct, r in bodies:
        if url in seen:
            continue
        seen.add(url)
        try:
            data = r.body()
        except Exception:
            continue
        frames = None
        try:
            im = Image.open(io.BytesIO(data))
            frames = getattr(im, "n_frames", 1)
        except Exception:
            if ct == "image/webp":
                frames = data.count(b"ANMF") or 1
            elif ct == "image/avif":
                frames = 2 if b"avis" in data[:64] else 1
        if frames and frames > 1:
            found.append({"url": url[:220], "type": ct, "frames": int(frames), "bytes": len(data)})
    return found


COOKIE_SELECTORS = [
    "#onetrust-reject-all-handler", "#onetrust-accept-btn-handler",
    "button:has-text('Reject all')", "button:has-text('Reject All')", "button:has-text('Decline')",
    "button:has-text('Accept all')", "button:has-text('Accept All')", "button:has-text('Accept cookies')",
    "button:has-text('Got it')",
]


def dismiss_cookies(page):
    for sel in COOKIE_SELECTORS:
        try:
            loc = page.locator(sel).first
            if loc.count() and loc.is_visible():
                loc.click(timeout=1500)
                page.wait_for_timeout(400)
                return sel
        except Exception:
            continue
    return None



def settle(page, ms=1500):
    try:
        page.wait_for_load_state("networkidle", timeout=12000)
    except Exception:
        pass
    page.wait_for_timeout(ms)


PAGE_INFO_JS = r"""
() => {
  const deepAll = (sel) => {
    const out = [];
    const walk = (root) => {
      for (const el of root.querySelectorAll('*')) { if (el.shadowRoot) walk(el.shadowRoot); }
      for (const el of root.querySelectorAll(sel)) out.push(el);
    };
    walk(document);
    return out;
  };
  const deepText = () => {
    let t = document.body ? document.body.innerText || '' : '';
    for (const el of document.querySelectorAll('*')) if (el.shadowRoot) t += '\n' + (el.shadowRoot.textContent || '');
    return t;
  };

  const de = document.documentElement, b = document.body;
  let scroller = null, best = 0;
  for (const el of deepAll('*')) {
    const cs = getComputedStyle(el);
    if (/(auto|scroll)/.test(cs.overflowY) && el.scrollHeight - el.clientHeight > 50 && el.clientHeight > innerHeight * 0.5) {
      if (el.scrollHeight > best) { best = el.scrollHeight; scroller = el; }
    }
  }
  const docH = Math.max(de.scrollHeight, b ? b.scrollHeight : 0);
  const winScrollable = docH - innerHeight > 50;
  return {
    docHeight: docH,
    innerScroller: !winScrollable && !!scroller,
    innerScrollHeight: scroller ? scroller.scrollHeight : null,
    viewport: {w: innerWidth, h: innerHeight},
  };
}
"""

SCROLL_JS = r"""
(y) => {
  const deepAll = (sel) => {
    const out = [];
    const walk = (root) => {
      for (const el of root.querySelectorAll('*')) { if (el.shadowRoot) walk(el.shadowRoot); }
      for (const el of root.querySelectorAll(sel)) out.push(el);
    };
    walk(document);
    return out;
  };
  const deepText = () => {
    let t = document.body ? document.body.innerText || '' : '';
    for (const el of document.querySelectorAll('*')) if (el.shadowRoot) t += '\n' + (el.shadowRoot.textContent || '');
    return t;
  };

  const de = document.documentElement, b = document.body;
  const docH = Math.max(de.scrollHeight, b ? b.scrollHeight : 0);
  if (docH - innerHeight > 50) { window.scrollTo(0, y); return window.scrollY; }
  let scroller = null, best = 0;
  for (const el of deepAll('*')) {
    const cs = getComputedStyle(el);
    if (/(auto|scroll)/.test(cs.overflowY) && el.scrollHeight - el.clientHeight > 50 && el.clientHeight > innerHeight * 0.5) {
      if (el.scrollHeight > best) { best = el.scrollHeight; scroller = el; }
    }
  }
  if (scroller) { scroller.scrollTop = y; return scroller.scrollTop; }
  window.scrollTo(0, y); return window.scrollY;
}
"""

INVENTORY_JS = r"""
() => {
  const MEDIA_TYPES = window.__pcMediaTypes || {};
  const deepAll = (sel) => {
    const out = [];
    const walk = (root) => {
      for (const el of root.querySelectorAll('*')) { if (el.shadowRoot) walk(el.shadowRoot); }
      for (const el of root.querySelectorAll(sel)) out.push(el);
    };
    walk(document);
    return out;
  };
  const deepText = () => {
    let t = document.body ? document.body.innerText || '' : '';
    for (const el of document.querySelectorAll('*')) if (el.shadowRoot) t += '\n' + (el.shadowRoot.textContent || '');
    return t;
  };
  const shadowHosts = [...document.querySelectorAll('*')].filter(e => e.shadowRoot).length;

  const vis = (el) => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
  const absTop = (el) => Math.round(el.getBoundingClientRect().top + scrollY);
  const vh = innerHeight;
  const imgs = deepAll('img');
  const srcOf = (i) => (i.currentSrc || i.src || "");
  const gifImgs = imgs.filter(i => /\.gif(\?|$)/i.test(srcOf(i)) || (MEDIA_TYPES[(i.currentSrc || i.src)] || '') === 'image/gif');
  const svgImgs = imgs.filter(i => /\.svg(\?|$)/i.test(srcOf(i)) || /^data:image\/svg/i.test(srcOf(i)));
  const videos = deepAll('video');
  const canvases = deepAll('canvas');
  const inlineSvgs = deepAll('svg');
  const iframes = deepAll('iframe');
  const lottie = deepAll('lottie-player, dotlottie-player, [data-animation-type="lottie"]');

  let animated = 0, transitioned = 0; const animNames = {};
  const all = deepAll('*');
  for (const el of all) {
    for (const pe of [null, '::before', '::after']) {
      const cs = getComputedStyle(el, pe);
      if (cs.animationName && cs.animationName !== 'none') {
        animated++;
        cs.animationName.split(',').map(s => s.trim()).forEach(n => animNames[n] = (animNames[n] || 0) + 1);
      }
      if (cs.transitionDuration && cs.transitionDuration.split(',').some(d => parseFloat(d) > 0)) transitioned++;
    }
  }
  let keyframes = 0, crossOriginSheets = 0;
  for (const ss of document.styleSheets) {
    try { for (const r of ss.cssRules) { if (r.type === CSSRule.KEYFRAMES_RULE) keyframes++; } }
    catch (e) { crossOriginSheets++; }
  }
  const html = document.documentElement.outerHTML;
  const scripts = [...document.scripts].map(s => s.src).filter(Boolean);
  const hay = html + " " + scripts.join(" ");
  const libs = {
    gsap: /\bgsap\b|TweenMax|ScrollTrigger/i.test(hay),
    framerMotion: /framer-motion|motion-dom/i.test(hay),
    framerSite: /framerusercontent|Made in Framer|framer\.com/i.test(hay),
    lenisSmoothScroll: /lenis/i.test(hay),
    locomotiveScroll: /locomotive-scroll/i.test(hay),
    lottie: /lottie/i.test(hay),
    threeOrWebgl: /three(\.min)?\.js|three\.module/i.test(scripts.join(" ")) || canvases.some(c => { try { return !!(c.getContext('webgl') || c.getContext('webgl2')); } catch (e) { return false; } }),
    aos: /\baos(\.min)?\.js|data-aos=/i.test(hay),
    webflow: /webflow/i.test(hay),
    nextjs: !!document.querySelector('#__NEXT_DATA__') || /\/_next\//.test(hay),
    lovable: /lovable/i.test(hay),
  };
  const generator = (document.querySelector('meta[name="generator"]') || {}).content || null;

  const fontUse = {};
  const textRoots = [document.body, ...[...document.querySelectorAll('*')].filter(e => e.shadowRoot).map(e => e.shadowRoot)];
  const walkers = textRoots.map(r => document.createTreeWalker(r, NodeFilter.SHOW_TEXT));
  const nextText = () => { while (walkers.length) { const x = walkers[0].nextNode(); if (x) return x; walkers.shift(); } return null; };
  let n;
  while ((n = nextText())) {
    if (!n.textContent.trim()) continue;
    const el = n.parentElement; if (!el || !vis(el)) continue;
    const cs = getComputedStyle(el);
    const fam = cs.fontFamily.split(',')[0].replace(/["']/g, '').trim();
    fontUse[fam] = fontUse[fam] || {elements: 0, sizes: {}};
    fontUse[fam].elements++;
    const sz = Math.round(parseFloat(cs.fontSize));
    fontUse[fam].sizes[sz] = (fontUse[fam].sizes[sz] || 0) + 1;
  }
  let loadedFonts = [];
  try { loadedFonts = [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + ' ' + f.weight + ' ' + f.style); } catch (e) {}

  const headings = deepAll('h1,h2,h3').filter(vis).slice(0, 30).map(h => ({
    tag: h.tagName, text: (h.innerText || '').trim().slice(0, 80),
    fontSize: Math.round(parseFloat(getComputedStyle(h).fontSize)),
    fontFamily: getComputedStyle(h).fontFamily.split(',')[0].replace(/["']/g, '').trim(),
  }));

  const inFold = (el) => { const r = el.getBoundingClientRect(); return r.bottom > 0 && r.top < vh && r.right > 0 && r.left < innerWidth && vis(el); };
  const foldArea = innerWidth * vh;
  let mediaArea = 0;
  for (const el of [...imgs, ...videos, ...canvases]) {
    if (!inFold(el)) continue;
    const r = el.getBoundingClientRect();
    const w = Math.min(r.right, innerWidth) - Math.max(r.left, 0);
    const h = Math.min(r.bottom, vh) - Math.max(r.top, 0);
    mediaArea += Math.max(0, w) * Math.max(0, h);
  }

  const media = [];
  for (const v of videos) media.push({type: 'video', src: (v.currentSrc || v.src || (v.querySelector('source') || {}).src || '').slice(0, 200),
      autoplay: v.autoplay, loop: v.loop, muted: v.muted, paused: v.paused,
      w: Math.round(v.getBoundingClientRect().width), h: Math.round(v.getBoundingClientRect().height), top: absTop(v)});
  for (const i of gifImgs) media.push({type: 'gif', src: srcOf(i).slice(0, 200), alt: i.alt,
      w: Math.round(i.getBoundingClientRect().width), h: Math.round(i.getBoundingClientRect().height), top: absTop(i)});

  const links = deepAll('a[href]');
  const internal = links.filter(a => { try { return new URL(a.href).host === location.host; } catch (e) { return false; } });
  const internalPaths = [...new Set(internal.map(a => { try { return new URL(a.href).pathname; } catch (e) { return ''; } }))].slice(0, 200);

  const sw = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth);
  const offenders = [];
  if (sw > innerWidth + 1) {
    for (const el of all) {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && (r.right > innerWidth + 1 || r.left < -1) && getComputedStyle(el).position !== 'fixed') {
        offenders.push({tag: el.tagName, cls: (el.className && el.className.toString().slice(0, 60)) || '', left: Math.round(r.left), right: Math.round(r.right), text: (el.innerText || '').trim().slice(0, 50)});
        if (offenders.length >= 12) break;
      }
    }
  }

  const fixed = all.filter(el => { const p = getComputedStyle(el).position; return (p === 'fixed' || p === 'sticky') && vis(el); })
    .map(el => { const r = el.getBoundingClientRect(); return {tag: el.tagName, pos: getComputedStyle(el).position, w: Math.round(r.width), h: Math.round(r.height), top: Math.round(r.top), text: (el.innerText || '').trim().slice(0, 60)}; })
    .filter(f => f.w * f.h > 400).slice(0, 12);

  const smallTargets = deepAll('a,button,[role=button]').filter(vis).filter(el => { const r = el.getBoundingClientRect(); return r.height < 44 || r.width < 44; }).length;

  const text = deepText();
  const readTimes = [...new Set((text.match(/\b\d+\s*(min|mins|minute|minutes)\b(\s*read)?/gi) || []))].slice(0, 20);

  return {
    title: document.title,
    metaDescription: (document.querySelector('meta[name=description]') || {}).content || null,
    generator,
    pageHeight: Math.max(document.documentElement.scrollHeight, document.body.scrollHeight),
    viewport: {w: innerWidth, h: innerHeight},
    counts: {
      images: imgs.length, gifImages: gifImgs.length, svgImages: svgImgs.length,
      inlineSvgs: inlineSvgs.length, videos: videos.length, canvases: canvases.length,
      lottieElements: lottie.length, iframes: iframes.length,
      elementsWithCssAnimation: animated, elementsWithCssTransition: transitioned,
      keyframesRules: keyframes, crossOriginStylesheets: crossOriginSheets,
      links: links.length, internalLinks: internal.length,
      domElements: all.length, shadowRoots: shadowHosts,
    },
    animationNames: Object.entries(animNames).sort((a, b) => b[1] - a[1]).slice(0, 15),
    libraries: libs,
    fonts: {used: fontUse, loadedFontFaces: [...new Set(loadedFonts)].slice(0, 30)},
    headings,
    aboveTheFold: {mediaAreaShare: +(mediaArea / foldArea).toFixed(3)},
    colors: {bodyBackground: getComputedStyle(document.body).backgroundColor, htmlBackground: getComputedStyle(document.documentElement).backgroundColor},
    media,
    imageFormats: (() => { const c = {}; for (const i of imgs) { const u = i.currentSrc || i.src || ''; let t = MEDIA_TYPES[u]; if (!t) { const m = u.match(/\.(avif|webp|gif|png|jpe?g|svg)(\?|$)/i); t = m ? 'image/' + m[1].toLowerCase() : (u.startsWith('data:') ? u.slice(5, u.indexOf(';')) : 'unknown'); } c[t] = (c[t] || 0) + 1; } return c; })(),
    internalPaths,
    horizontalOverflow: {scrollWidth: sw, viewportWidth: innerWidth, overflows: sw > innerWidth + 1, offenders},
    fixedOrSticky: fixed,
    smallTapTargets: smallTargets,
    wordCount: text.split(/\s+/).filter(Boolean).length,
    readingTimeLabels: readTimes,
  };
}
"""


def current_scroll(page):
    return page.evaluate("() => window.scrollY || 0")


def warm_lazy_media(page):
    """Scroll through the page with real wheel events so lazy media AND scroll-triggered
    reveals (Lenis, IntersectionObserver, scroll-linked animation) actually run, then return to top.
    Programmatic window.scrollTo left reveal-animated media blank in full-page captures on uxbyash.com."""
    vp = page.viewport_size
    page.mouse.move(vp["width"] // 2, vp["height"] // 2)
    info = page.evaluate(PAGE_INFO_JS)
    total = min(max(info["docHeight"], info["innerScrollHeight"] or 0), MAX_PAGE_PX)
    step = int(vp["height"] * 0.6)
    y = 0
    guard = 0
    while y < total and guard < 300:
        page.mouse.wheel(0, step)
        page.wait_for_timeout(260)
        y += step
        guard += 1
        info2 = page.evaluate(PAGE_INFO_JS)
        total = min(max(info2["docHeight"], info2["innerScrollHeight"] or 0), MAX_PAGE_PX)
    page.wait_for_timeout(700)
    guard = 0
    while current_scroll(page) > 0 and guard < 400:
        page.mouse.wheel(0, -vp["height"])
        page.wait_for_timeout(60)
        guard += 1
    page.evaluate(SCROLL_JS, 0)
    page.wait_for_timeout(1200)
    try:
        page.evaluate("""() => { const roots=[document, ...[...document.querySelectorAll('*')].filter(e=>e.shadowRoot).map(e=>e.shadowRoot)];
            const imgs = roots.flatMap(r => [...r.querySelectorAll('img')]);
            return Promise.all(imgs.map(i => i.complete ? 1 : new Promise(r => {i.onload = i.onerror = r; setTimeout(r, 3000)}))); }""")
    except Exception:
        pass


HIDE_FIXED_JS = """() => {
  const roots = [document, ...[...document.querySelectorAll('*')].filter(e => e.shadowRoot).map(e => e.shadowRoot)];
  let n = 0;
  for (const r of roots) for (const el of r.querySelectorAll('*')) {
    const pos = getComputedStyle(el).position;
    if (pos === 'fixed' || pos === 'sticky') {
      const b = el.getBoundingClientRect();
      if (b.height >= innerHeight * 0.95 && b.width >= innerWidth * 0.95) continue; // full-screen layout wrappers
      el.setAttribute('data-pc-hidden', el.style.visibility || '');
      el.style.setProperty('visibility', 'hidden', 'important');
      n++;
    }
  }
  return n;
}"""


def stitch_full_page(page, out_png, mobile=False):
    """Build a full-page image from viewport screenshots taken while scrolling with wheel events.
    Why: Chromium's full_page screenshot renders <video> frames washed-out/blank (seen on
    bai.framer.website case studies), and programmatic scrollTo can skip scroll-reveal animations.
    Fixed/sticky elements are hidden after the first tile so they are not repeated at every seam."""
    import io
    vp = page.viewport_size
    dsf = 2 if mobile else 1
    page.mouse.move(vp["width"] // 2, vp["height"] // 2)
    guard = 0
    while current_scroll(page) > 0 and guard < 400:
        page.mouse.wheel(0, -vp["height"]); page.wait_for_timeout(50); guard += 1
    page.evaluate(SCROLL_JS, 0)
    page.wait_for_timeout(800)
    tiles = []
    H = page.evaluate(PAGE_INFO_JS)
    total = min(max(H["docHeight"], H["innerScrollHeight"] or 0), MAX_PAGE_PX)
    step = int(vp["height"] * 0.85)
    last_y = -1
    stuck = 0
    while True:
        y = int(current_scroll(page))
        page.wait_for_timeout(650)
        tiles.append((y, Image.open(io.BytesIO(page.screenshot())).convert("RGB")))
        if y + vp["height"] >= total - 2:
            break
        if len(tiles) == 1:
            page.evaluate(HIDE_FIXED_JS)
        page.mouse.wheel(0, step)
        page.wait_for_timeout(350)
        ny = int(current_scroll(page))
        if ny == y:
            stuck += 1
            if stuck >= 3:
                break
        else:
            stuck = 0
        info = page.evaluate(PAGE_INFO_JS)
        total = min(max(info["docHeight"], info["innerScrollHeight"] or 0), MAX_PAGE_PX)
        if len(tiles) > 120:
            break
    bottom = max(t[0] + vp["height"] for t in tiles)
    canvas = Image.new("RGB", (vp["width"] * dsf, bottom * dsf), "white")
    for y, im in tiles:
        canvas.paste(im, (0, y * dsf))
    canvas.save(out_png)
    # restore hidden elements and go back to top
    page.evaluate("""() => { const roots=[document, ...[...document.querySelectorAll('*')].filter(e=>e.shadowRoot).map(e=>e.shadowRoot)];
        for (const r of roots) for (const el of r.querySelectorAll('[data-pc-hidden]')) { el.style.visibility = el.getAttribute('data-pc-hidden'); el.removeAttribute('data-pc-hidden'); } }""")
    guard = 0
    while current_scroll(page) > 0 and guard < 400:
        page.mouse.wheel(0, -vp["height"]); page.wait_for_timeout(40); guard += 1
    page.evaluate(SCROLL_JS, 0)
    page.wait_for_timeout(600)
    return len(tiles), canvas.size



def slice_full(png, out_dir, prefix, strip_h, max_strips):
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob(prefix + "_strip_*.png"):
        old.unlink()
    im = Image.open(png).convert("RGB")
    W, H = im.size
    n = math.ceil(H / strip_h)
    if n > max_strips:
        strip_h = math.ceil(H / max_strips)
        n = math.ceil(H / strip_h)
    paths = []
    for i in range(n):
        top = i * strip_h
        crop = im.crop((0, top, W, min(H, top + strip_h)))
        bar = 28
        canvas = Image.new("RGB", (crop.width, crop.height + bar), (20, 20, 20))
        canvas.paste(crop, (0, bar))
        d = ImageDraw.Draw(canvas)
        d.text((8, 6), "%s strip %d/%d  y=%d-%dpx of %dpx" % (prefix, i + 1, n, top, min(H, top + strip_h), H),
               fill=(255, 255, 255), font=font(15))
        p = out_dir / ("%s_strip_%02d.png" % (prefix, i + 1))
        canvas.save(p)
        paths.append(str(p))
    return paths, (W, H)


def hover_media(page, limit=2):
    hovered = 0
    els = page.query_selector_all("a[href], video, img")
    seen = []
    vp = page.viewport_size
    for el in els:
        if hovered >= limit:
            break
        try:
            box = el.bounding_box()
            if not box or box["width"] < 120 or box["height"] < 80:
                continue
            cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
            if not (0 < cx < vp["width"] and 0 < cy < vp["height"]):
                continue
            if any(abs(cx - sx) < 40 and abs(cy - sy) < 40 for sx, sy in seen):
                continue
            seen.append((cx, cy))
            page.mouse.move(cx, cy, steps=12)
            page.wait_for_timeout(1100)
            hovered += 1
        except Exception:
            continue
    page.mouse.move(5, 5)
    return hovered


def record_scroll_video(browser, url, vp, out_mp4, mobile=False):
    tmp = out_mp4.parent / ("_video_tmp_" + ("m" if mobile else "d"))
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir(parents=True)
    kw = ctx_kwargs(vp, mobile)
    kw.update(record_video_dir=str(tmp), record_video_size=vp)
    ctx = browser.new_context(**kw)
    page = ctx.new_page()
    t_ctx = time.time()
    marks = {}
    page.goto(url, wait_until="commit", timeout=60000)
    marks["nav_commit"] = round(time.time() - t_ctx, 2)
    try:
        page.wait_for_load_state("load", timeout=30000)
    except Exception:
        pass
    marks["load_event"] = round(time.time() - t_ctx, 2)
    page.wait_for_timeout(4500)  # hold on hero so intro animation plays fully
    dismiss_cookies(page)
    # hover hero cards
    if not mobile:
        hover_media(page, limit=2)
    info = page.evaluate(PAGE_INFO_JS)
    total = min(max(info["docHeight"], info["innerScrollHeight"] or 0), MAX_PAGE_PX)
    marks["scroll_start"] = round(time.time() - t_ctx, 2)
    steps = 14
    for i in range(1, steps + 1):
        end_y = max(total - vp["height"], 0)
        target = int(end_y * i / steps)
        cur = int(end_y * (i - 1) / steps)
        for k in range(1, 25):
            t = k / 24
            e = t * t * (3 - 2 * t)
            page.evaluate(SCROLL_JS, int(cur + (target - cur) * e))
            page.wait_for_timeout(28)
        page.wait_for_timeout(700)
        if not mobile and i in (3, 7, 11):
            hover_media(page, limit=2)
        info = page.evaluate(PAGE_INFO_JS)
        total = min(max(info["docHeight"], info["innerScrollHeight"] or 0), MAX_PAGE_PX)
    marks["scroll_end"] = round(time.time() - t_ctx, 2)
    page.wait_for_timeout(800)
    page.evaluate(SCROLL_JS, 0)
    page.wait_for_timeout(1200)
    video = page.video
    ctx.close()
    webm = Path(video.path())
    run(["ffmpeg", "-y", "-v", "error", "-i", str(webm), "-vf", "fps=30,format=yuv420p",
         "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-movflags", "+faststart", str(out_mp4)])
    shutil.rmtree(tmp, ignore_errors=True)
    marks["video_duration"] = round(ffprobe_duration(out_mp4), 2)
    return marks


def extract_frame(mp4, t, out):
    run(["ffmpeg", "-y", "-v", "error", "-ss", "%.3f" % max(t, 0), "-i", str(mp4), "-frames:v", "1", str(out)])
    return out.exists()


def contact_sheet(mp4, marks, out_png, frames_dir, n_scroll=8):
    frames_dir.mkdir(parents=True, exist_ok=True)
    for old in frames_dir.glob("*.png"):
        old.unlink()
    dur = marks["video_duration"]
    base = marks["nav_commit"]
    items = [(base + t, "hero +%.1fs" % t) for t in (0.3, 1.0, 2.0, 3.5)]
    s0, s1 = marks["scroll_start"], marks["scroll_end"]
    for i in range(n_scroll):
        items.append((s0 + (s1 - s0) * (i + 0.5) / n_scroll, "scroll %d/%d" % (i + 1, n_scroll)))
    tiles = []
    for idx, (t, label) in enumerate(items):
        t = min(t, max(dur - 0.1, 0))
        p = frames_dir / ("frame_%02d.png" % idx)
        if extract_frame(mp4, t, p):
            tiles.append((p, "%s  (video %.1fs)" % (label, t)))
    if not tiles:
        return None
    cols = 4
    tw = 640
    first = Image.open(tiles[0][0])
    th = int(tw * first.height / first.width)
    label_h = 34
    rows = math.ceil(len(tiles) / cols)
    pad = 12
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * (th + label_h) + (rows + 1) * pad), (18, 18, 18))
    d = ImageDraw.Draw(sheet)
    f = font(20)
    for i, (p, label) in enumerate(tiles):
        r, c = divmod(i, cols)
        x = pad + c * (tw + pad)
        y = pad + r * (th + label_h + pad)
        d.text((x + 4, y + 6), label, fill=(255, 255, 255), font=f)
        im = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
        sheet.paste(im, (x, y + label_h))
    sheet.save(out_png)
    return str(out_png)


def motion_energy(mp4, t0, t1, fps=10):
    """Mean frame-to-frame pixel change (0-255) between t0 and t1: crude 'is anything moving' signal."""
    try:
        import numpy as np
    except ImportError:
        return None
    w, h = 320, 200
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.2f" % t0, "-to", "%.2f" % t1, "-i", str(mp4),
                        "-vf", "fps=%d,scale=%d:%d,format=gray" % (fps, w, h), "-f", "rawvideo", "-"], capture_output=True)
    buf = np.frombuffer(r.stdout, dtype=np.uint8)
    n = len(buf) // (w * h)
    if n < 2:
        return None
    fr = buf[: n * w * h].reshape(n, h, w).astype(np.int16)
    diffs = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
    return {"frames": int(n), "mean_change": round(float(diffs.mean()), 3),
            "max_change": round(float(diffs.max()), 3),
            "share_frames_moving": round(float((diffs > 0.5).mean()), 3)}


def capture_static(browser, url, vp, out, mobile, max_strips):
    tag = "mobile" if mobile else "desktop"
    ctx = browser.new_context(**ctx_kwargs(vp, mobile))
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)[:200]))
    types, bodies = attach_media_tracker(page)
    resp = page.goto(url, wait_until="load", timeout=60000)
    settle(page, 4000)
    cookie = dismiss_cookies(page)
    page.screenshot(path=str(out / (tag + "_atf.png")))
    page.evaluate("t => window.__pcMediaTypes = t", types)
    inv = page.evaluate(INVENTORY_JS)
    inv["httpStatus"] = resp.status if resp else None
    inv["finalUrl"] = page.url
    warm_lazy_media(page)
    info = page.evaluate(PAGE_INFO_JS)
    stitched_tiles = None
    try:
        stitched_tiles, stitched_size = stitch_full_page(page, out / (tag + "_stitched.png"), mobile)
    except Exception as e:
        stitched_size = None
        print("stitch failed:", e, flush=True)
    warm_lazy_media(page)
    note = None
    try:
        if info["innerScroller"]:
            note = "page scrolls inside an inner container; full-page capture may be partial"
        page.screenshot(path=str(out / (tag + "_full.png")), full_page=True)
    except Exception as e:
        note = "full_page screenshot failed: %s" % e
        page.screenshot(path=str(out / (tag + "_full.png")))
    page.evaluate("t => window.__pcMediaTypes = t", types)
    anim = animated_images(bodies)
    inv_after = page.evaluate(INVENTORY_JS)
    inv["countsAfterScroll"] = inv_after["counts"]
    inv["imageFormatsAfterScroll"] = inv_after.get("imageFormats")
    inv["animatedImageFiles"] = anim
    from collections import Counter
    inv["networkMediaTypes"] = dict(Counter(types.values()))
    inv["pageHeightAfterScroll"] = inv_after["pageHeight"]
    inv["horizontalOverflowAfterScroll"] = inv_after["horizontalOverflow"]
    inv["jsErrors"] = errors[:10]
    inv["fullPageNote"] = note
    inv["innerScroller"] = info["innerScroller"]
    inv["cookieBannerDismissed"] = cookie
    ctx.close()
    src_full = out / (tag + "_stitched.png") if stitched_tiles else out / (tag + "_full.png")
    inv["fullPageSource"] = "stitched viewport screenshots" if stitched_tiles else "native full_page screenshot"
    inv["stitchedTiles"] = stitched_tiles
    strips, size = slice_full(src_full, out / "strips", tag, 1800 if not mobile else 2600, max_strips)
    inv["fullPageImageSize"] = {"w": size[0], "h": size[1]}
    return inv, strips


CASE_STUDY_PATTERNS = (r"/work/", r"/works/[^/]+", r"/case-stud", r"/casestud", r"/project", r"/portfolio/", r"/projects?/", r"/selected", r"/featured/")
GENERIC_NAV_NAMES = {"about", "about-me", "contact", "games", "experiments", "apps", "works", "work", "blog", "resume", "cv",
                     "writing", "articles", "notes", "journal", "play", "lab", "labs", "mentoring", "youtube", "community",
                     "services", "shop", "store", "press", "links", "now", "uses", "home", "index", "privacy", "terms",
                     "newsletter", "podcast", "speaking", "testimonials", "design-system", "login", "sign-in", "search"}
ASSET_EXT = (".pdf", ".zip", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".mp4", ".mov", ".xml", ".txt", ".json", ".ico")


def link_priority(path):
    """Lower sorts first. 0 = explicit case-study URL, 1 = other deep path (2+ segments),
    2 = single-segment page that is not generic nav, 3 = generic nav/listing page, 9 = skip."""
    p = (path or "").split("?")[0].split("#")[0].rstrip("/").lower()
    if not p or p.endswith(ASSET_EXT):
        return 9
    segs = [x for x in p.split("/") if x]
    if not segs:
        return 9
    if any(re.search(pat, p + "/") for pat in CASE_STUDY_PATTERNS) and not (len(segs) == 1 and segs[0] in GENERIC_NAV_NAMES):
        return 0
    if len(segs) == 1 and segs[0] in GENERIC_NAV_NAMES:
        return 3
    if len(segs) >= 2:
        return 1 if segs[0] not in GENERIC_NAV_NAMES or segs[0] in ("work", "works", "projects", "project", "portfolio") else 3
    return 2


def pick_crawl_links(paths, base_path, n):
    """Case-study-looking URLs first, then deeper project paths, then other pages, then generic nav pages
    (fallback only). Stable within a tier so DOM order is preserved."""
    seen, ranked = set(), []
    for i, pth in enumerate(paths):
        key = (pth or "").split("#")[0].rstrip("/") or "/"
        if key in ("/", "", (base_path or "").rstrip("/")) or key in seen:
            continue
        seen.add(key)
        pr = link_priority(key)
        if pr == 9:
            continue
        ranked.append((pr, i, key))
    ranked.sort()
    return [k for _, _, k in ranked[:n]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--out", default=None)
    ap.add_argument("--max-strips", type=int, default=16)
    ap.add_argument("--no-video", action="store_true")
    ap.add_argument("--crawl", type=int, default=0, help="also capture up to N internal pages linked from this page, case-study URLs (/work/, /case-study, /project, /portfolio/) first, generic nav pages last (stills + inventory, no video)")
    a = ap.parse_args()
    url = a.url if re.match(r"^https?://", a.url) else "https://" + a.url
    out = Path(a.out or (Path(__file__).resolve().parent / "captures" / slug(url)))
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    result = {"url": url, "capturedAt": time.strftime("%Y-%m-%d %H:%M:%S %Z"), "files": {}}
    with sync_playwright() as p:
        browser = launch(p)
        print("[1/4] desktop stills", url, flush=True)
        d_inv, d_strips = capture_static(browser, url, DESKTOP, out, False, a.max_strips)
        print("[2/4] mobile stills", flush=True)
        m_inv, m_strips = capture_static(browser, url, MOBILE, out, True, a.max_strips)
        result["desktop"] = d_inv
        result["mobile"] = m_inv
        result["files"]["desktop_strips"] = d_strips
        result["files"]["mobile_strips"] = m_strips
        if not a.no_video:
            print("[3/4] desktop scroll video", flush=True)
            dm = record_scroll_video(browser, url, DESKTOP, out / "scroll_desktop.mp4", mobile=False)
            print("[4/4] mobile scroll video", flush=True)
            mm = record_scroll_video(browser, url, MOBILE, out / "scroll_mobile.mp4", mobile=True)
            result["videoTimeline"] = {"desktop": dm, "mobile": mm}
            cs = contact_sheet(out / "scroll_desktop.mp4", dm, out / "contact_sheet.png", out / "frames")
            result["files"]["contact_sheet"] = cs
            base = dm["nav_commit"]
            result["motion"] = {
                "hero_first_4s": motion_energy(out / "scroll_desktop.mp4", base, base + 4.0),
                "scroll_phase": motion_energy(out / "scroll_desktop.mp4", dm["scroll_start"], dm["scroll_end"]),
                "note": "mean_change = avg per-pixel grayscale change between frames sampled at 10fps (0-255). ~0 means static.",
            }
        browser.close()
    for f in ["desktop_atf.png", "mobile_atf.png", "desktop_full.png", "mobile_full.png",
              "desktop_stitched.png", "mobile_stitched.png",
              "scroll_desktop.mp4", "scroll_mobile.mp4", "contact_sheet.png"]:
        if (out / f).exists():
            result["files"][f] = str(out / f)
    result["elapsedSeconds"] = round(time.time() - t0, 1)
    if a.crawl:
        from urllib.parse import urljoin
        base = urlparse(result["desktop"].get("finalUrl") or url)
        chosen = pick_crawl_links(result["desktop"].get("internalPaths", []), base.path, a.crawl)
        links = [urljoin(f"{base.scheme}://{base.netloc}", pth) for pth in chosen]
        result["crawlSelection"] = chosen
        result["subpages"] = {}
        with sync_playwright() as p:
            browser = launch(p)
            for link in links:
                sub = out / "pages" / slug(link)
                sub.mkdir(parents=True, exist_ok=True)
                try:
                    print("[crawl]", link, flush=True)
                    di, ds = capture_static(browser, link, DESKTOP, sub, False, a.max_strips)
                    mi, ms = capture_static(browser, link, MOBILE, sub, True, a.max_strips)
                    result["subpages"][link] = {"dir": str(sub), "desktop": di, "mobile": mi}
                except Exception as e:
                    result["subpages"][link] = {"error": str(e)[:300]}
            browser.close()
    (out / "inventory.json").write_text(json.dumps(result, indent=2))
    print(json.dumps({"out": str(out), "elapsed": result["elapsedSeconds"],
                      "files": sorted(result["files"].keys())}, indent=2))


if __name__ == "__main__":
    main()
