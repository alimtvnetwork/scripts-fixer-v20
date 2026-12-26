"""Folder-21 and Awansoft Playwright browser-side JavaScript probes and DOM guards."""

JS_IS_VISIBLE = """
const isVis = (el) => {
  if (!el) return false;
  const st = window.getComputedStyle(el);
  if (st.display === 'none' || st.visibility === 'hidden' || st.pointerEvents === 'none') return false;
  if (parseFloat(st.opacity || '1') <= 0.05) return false;
  const r = el.getBoundingClientRect();
  return r.width > 0 && r.height > 0;
};
"""

JS_FIND_TARGETS = JS_IS_VISIBLE + """
const findTargetNodes = (xpaths, cssList, isOnlyInteractive) => {
  const out = [];
  for (const xp of (xpaths || [])) {
    try {
      const snap = document.evaluate(xp, document, null, XPathResult.ORDERED_NODE_SNAPSHOT_TYPE, null);
      for (let i = 0; i < snap.snapshotLength; i++) {
        const node = snap.snapshotItem(i);
        if (!node || node.nodeType !== 1) continue;
        const disabled = Boolean(node.disabled) || node.getAttribute('aria-disabled') === 'true';
        if (isVis(node) && (!isOnlyInteractive || !disabled)) out.push(node);
      }
    } catch (_) {}
  }
  if (out.length > 0) return out;
  for (const sel of (cssList || [])) {
    try {
      for (const node of document.querySelectorAll(sel)) {
        const disabled = Boolean(node.disabled) || node.getAttribute('aria-disabled') === 'true';
        if (isVis(node) && (!isOnlyInteractive || !disabled)) out.push(node);
      }
    } catch (_) {}
  }
  return out;
};
"""

JS_CHECK_UNOCCLUDED_POINT = JS_FIND_TARGETS + """
({ xpaths, cssSelectors, avoidTexts, checkOcclusion }) => {
  const nodes = findTargetNodes(xpaths, cssSelectors, true);
  if (nodes.length === 0) return { ok: false, reason: 'not_found', hitText: '' };
  const el = nodes[0];
  el.scrollIntoView({ behavior: 'instant', block: 'center', inline: 'nearest' });
  const r = el.getBoundingClientRect();
  if (!checkOcclusion) return { ok: true, x: r.left + r.width / 2, y: r.top + r.height / 2, hitText: '' };
  const isBlocked = (hit) => {
    if (!hit) return true;
    const txt = (hit.innerText || hit.textContent || hit.getAttribute('aria-label') || '').trim().toLowerCase();
    if ((avoidTexts || []).some((a) => txt.includes(a))) return true;
    return !(hit === el || el.contains(hit) || hit.contains(el));
  };
  const probes = [[0.5, 0.5], [0.25, 0.25], [0.25, 0.75], [0.75, 0.25], [0.15, 0.5]];
  let lastHit = '';
  for (const [rx, ry] of probes) {
    const cx = r.left + r.width * rx;
    const cy = r.top + r.height * ry;
    if (cx < 0 || cy < 0 || cx > window.innerWidth || cy > window.innerHeight) continue;
    const hit = document.elementFromPoint(cx, cy);
    if (hit) lastHit = (hit.innerText || hit.textContent || hit.getAttribute('aria-label') || hit.tagName).trim();
    if (!isBlocked(hit)) return { ok: true, x: cx, y: cy, hitText: '' };
  }
  return { ok: false, reason: 'occluded', hitText: lastHit };
}
"""

JS_SET_NATIVE_INPUT = JS_FIND_TARGETS + """
({ xpaths, cssSelectors, value }) => {
  const nodes = findTargetNodes(xpaths, cssSelectors, true);
  if (nodes.length === 0) return false;
  const el = nodes[0];
  el.scrollIntoView({ behavior: 'instant', block: 'center', inline: 'nearest' });
  el.focus();
  const proto = el.tagName === 'TEXTAREA' ? window.HTMLTextAreaElement.prototype : window.HTMLInputElement.prototype;
  const desc = Object.getOwnPropertyDescriptor(proto, 'value');
  if (desc && desc.set) { desc.set.call(el, value); } else { el.value = value; }
  if (el._valueTracker) { el._valueTracker.setValue('__agm_reset__'); }
  el.dispatchEvent(new Event('input', { bubbles: true, cancelable: true }));
  el.dispatchEvent(new Event('change', { bubbles: true, cancelable: true }));
  return el.value === value;
}
"""

JS_SAMPLE_COMPUTED_STYLE_AND_PSEUDO = """
(selector) => {
  const el = document.querySelector(selector);
  if (!el) return { found: false };
  el.scrollIntoView({ behavior: 'instant', block: 'center', inline: 'nearest' });
  const cs = window.getComputedStyle(el);
  const b = window.getComputedStyle(el, '::before');
  const a = window.getComputedStyle(el, '::after');
  const rect = el.getBoundingClientRect();
  return {
    found: true,
    rect: { x: rect.x, y: rect.y, width: rect.width, height: rect.height },
    self: { fontFamily: cs.fontFamily, fontSize: cs.fontSize, color: cs.color, opacity: cs.opacity, backgroundImage: cs.backgroundImage, backgroundClip: cs.backgroundClip, borderWidth: cs.borderWidth },
    before: { content: b.content, borderWidth: b.borderWidth, transform: b.transform, opacity: b.opacity, backgroundImage: b.backgroundImage },
    after: { content: a.content, borderWidth: a.borderWidth, transform: a.transform, opacity: a.opacity, backgroundImage: a.backgroundImage }
  };
}
"""

JS_CHECK_HORIZONTAL_OVERFLOW = JS_IS_VISIBLE + """
() => {
  const innerWidth = window.innerWidth;
  const scrollWidth = document.documentElement.scrollWidth;
  const overflowPx = Math.max(0, scrollWidth - innerWidth);
  const offenders = [];
  if (overflowPx > 0) {
    for (const el of document.querySelectorAll('body *')) {
      if (!isVis(el)) continue;
      const r = el.getBoundingClientRect();
      if (r.right > innerWidth + 1) {
        offenders.push({
          tag: el.tagName.toLowerCase(),
          id: el.id || '',
          right: Math.round(r.right),
          innerWidth,
        });
        if (offenders.length >= 10) break;
      }
    }
  }
  return {
    isOk: overflowPx <= 0,
    innerWidth,
    scrollWidth,
    overflowPx,
    offenders,
  };
}
"""

JS_CHECK_CONTRAST_PAIRS = JS_IS_VISIBLE + """
(options) => {
  const cfg = options || {};
  const minRatio = typeof cfg.minRatio === 'number' ? cfg.minRatio : 4.5;
  const maxSamples = typeof cfg.maxSamples === 'number' ? cfg.maxSamples : 200;
  const parseRgba = (css) => {
    const m = (css || '').match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)(?:,\\s*([\\d.]+))?\\)/i);
    if (!m) return null;
    return [Number(m[1]), Number(m[2]), Number(m[3]), m[4] === undefined ? 1 : Number(m[4])];
  };
  const blend = (fg, bg) => {
    const a = fg[3];
    return [
      Math.round(fg[0] * a + bg[0] * (1 - a)),
      Math.round(fg[1] * a + bg[1] * (1 - a)),
      Math.round(fg[2] * a + bg[2] * (1 - a)),
      1,
    ];
  };
  const effectiveBg = (el) => {
    const layers = [];
    let cur = el;
    while (cur && cur.nodeType === 1) {
      const bg = parseRgba(window.getComputedStyle(cur).backgroundColor);
      if (bg && bg[3] > 0.01) {
        layers.push(bg);
        if (bg[3] >= 0.99) break;
      }
      cur = cur.parentElement;
    }
    let out = [255, 255, 255, 1];
    for (let i = layers.length - 1; i >= 0; i--) out = blend(layers[i], out);
    return out;
  };
  const luminance = ([r, g, b]) => {
    const ch = [r, g, b].map((v) => {
      const s = v / 255;
      return s <= 0.03928 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2];
  };
  const ratioOf = (fg, bg) => {
    const l1 = luminance(fg);
    const l2 = luminance(bg);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  };
  const selector = cfg.selector || 'h1, h2, h3, p, span, td, th, button, a, label, input, select, textarea, [role="tab"]';
  const lowContrast = [];
  let checked = 0;
  for (const el of document.querySelectorAll(selector)) {
    if (checked >= maxSamples) break;
    if (!isVis(el)) continue;
    const text = (el.innerText || el.textContent || '').trim();
    if (!text) continue;
    const fg = parseRgba(window.getComputedStyle(el).color);
    if (!fg || fg[3] <= 0.1) continue;
    const bg = effectiveBg(el);
    const ratio = ratioOf(fg, bg);
    checked += 1;
    if (ratio < minRatio) {
      lowContrast.push({
        tag: el.tagName.toLowerCase(),
        id: el.id || '',
        text: text.slice(0, 48),
        ratio: Number(ratio.toFixed(2)),
        minRatio,
      });
    }
  }
  return {
    isOk: lowContrast.length === 0,
    checkedCount: checked,
    lowContrast,
  };
}
"""

JS_CHECK_BROKEN_MEDIA_AND_LINKS = """
() => {
  const brokenImages = [];
  for (const img of document.querySelectorAll('img')) {
    if (!img.complete || img.naturalWidth === 0) {
      brokenImages.push({ src: img.getAttribute('src') || '', alt: img.getAttribute('alt') || '' });
    }
  }
  const brokenLinks = [];
  for (const a of document.querySelectorAll('a')) {
    const href = (a.getAttribute('href') || '').trim();
    if (!href || href === '#' || href.toLowerCase().startsWith('javascript:')) {
      brokenLinks.push({ href, text: (a.textContent || '').trim().slice(0, 48) });
      continue;
    }
    if (href.startsWith('#') && href.length > 1) {
      const targetId = href.slice(1);
      if (!document.getElementById(targetId)) {
        brokenLinks.push({ href, text: (a.textContent || '').trim().slice(0, 48) });
      }
    }
  }
  return {
    isOk: brokenImages.length === 0 && brokenLinks.length === 0,
    imageCount: document.querySelectorAll('img').length,
    linkCount: document.querySelectorAll('a').length,
    brokenImages,
    brokenLinks,
  };
}
"""

JS_CHECK_INPUT_BORDER_CONTRAST = JS_IS_VISIBLE + """
(options) => {
  const minRatio = (options && options.minRatio) || 3.0;
  const parseRgba = (css) => {
    const m = (css || '').match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)(?:,\\s*([\\d.]+))?\\)/i);
    return m ? [Number(m[1]), Number(m[2]), Number(m[3]), m[4] === undefined ? 1 : Number(m[4])] : null;
  };
  const lum = ([r, g, b]) => {
    const ch = [r, g, b].map((v) => { const s = v / 255; return s <= 0.03928 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4); });
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2];
  };
  const ratio = (a, b) => (Math.max(lum(a), lum(b)) + 0.05) / (Math.min(lum(a), lum(b)) + 0.05);
  const bgOf = (el) => {
    let cur = el.parentElement;
    while (cur && cur.nodeType === 1) {
      const bg = parseRgba(window.getComputedStyle(cur).backgroundColor);
      if (bg && bg[3] > 0.5) return bg;
      cur = cur.parentElement;
    }
    return [255, 255, 255, 1];
  };
  const offenders = [];
  for (const el of document.querySelectorAll('input:not([type="hidden"]):not([type="range"]):not([type="checkbox"]):not([type="radio"]), select, textarea')) {
    if (!isVis(el)) continue;
    const border = parseRgba(window.getComputedStyle(el).borderTopColor);
    if (!border || border[3] <= 0.1) continue;
    const r = ratio(border, bgOf(el));
    if (r < minRatio) offenders.push({ tag: el.tagName.toLowerCase(), id: el.id || '', ratio: Number(r.toFixed(2)) });
  }
  return { isOk: offenders.length === 0, offenders };
}
"""

JS_CHECK_SIBLING_OVERLAP = JS_IS_VISIBLE + """
() => {
  const nodes = Array.from(document.querySelectorAll('button, a, [role="tab"], input:not([type="hidden"]), select')).filter(isVis);
  const overlaps = [];
  for (let i = 0; i < nodes.length; i++) {
    const a = nodes[i].getBoundingClientRect();
    for (let j = i + 1; j < nodes.length; j++) {
      if (nodes[i].contains(nodes[j]) || nodes[j].contains(nodes[i])) continue;
      const b = nodes[j].getBoundingClientRect();
      const ix = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      const iy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (ix > 2 && iy > 2) {
        overlaps.push({ a: (nodes[i].textContent || nodes[i].id || nodes[i].tagName).trim().slice(0, 24), b: (nodes[j].textContent || nodes[j].id || nodes[j].tagName).trim().slice(0, 24) });
        if (overlaps.length >= 20) return { isOk: false, overlaps };
      }
    }
  }
  return { isOk: overlaps.length === 0, overlaps };
}
"""

JS_CHECK_NOTIFICATION_HEALTH = JS_IS_VISIBLE + """
() => {
  const toasts = Array.from(document.querySelectorAll('.gm-toast-card, [role="status"], [role="alert"], [data-toast-item]')).filter(isVis);
  const issues = [];
  if (toasts.length > 3) issues.push({ issue: 'too_many_toasts', count: toasts.length });
  const blockers = Array.from(document.querySelectorAll('[type="submit"], header, [role="dialog"] button')).filter(isVis);
  for (const t of toasts) {
    const closeBtn = t.querySelector('button[aria-label*="Dismiss"], button[aria-label*="Close"], .gm-toast-close, [toast-close]');
    if (closeBtn && parseFloat(window.getComputedStyle(closeBtn).opacity || '1') <= 0.5) {
      issues.push({ issue: 'hidden_close_btn' });
    }
    const tr = t.getBoundingClientRect();
    for (const b of blockers) {
      if (t.contains(b)) continue;
      const br = b.getBoundingClientRect();
      if (Math.min(tr.right, br.right) - Math.max(tr.left, br.left) > 2 && Math.min(tr.bottom, br.bottom) - Math.max(tr.top, br.top) > 2) {
        issues.push({ issue: 'toast_overlap', target: b.tagName.toLowerCase() });
      }
    }
  }
  return { isOk: issues.length === 0, count: toasts.length, issues };
}
"""

JS_RUN_DOM_AUDIT = (
    "(options) => {\n"
    + JS_CHECK_UNOCCLUDED_POINT.replace("\n({ xpaths,", "\nconst checkUnoccluded = ({ xpaths,")
    + "\nconst checkOverflow = "
    + JS_CHECK_HORIZONTAL_OVERFLOW.replace(JS_IS_VISIBLE, "").strip()
    + ";\nconst checkContrast = "
    + JS_CHECK_CONTRAST_PAIRS.replace(JS_IS_VISIBLE, "").strip()
    + ";\nconst checkInputBorders = "
    + JS_CHECK_INPUT_BORDER_CONTRAST.replace(JS_IS_VISIBLE, "").strip()
    + ";\nconst checkSiblingOverlap = "
    + JS_CHECK_SIBLING_OVERLAP.replace(JS_IS_VISIBLE, "").strip()
    + ";\nconst checkNotifications = "
    + JS_CHECK_NOTIFICATION_HEALTH.replace(JS_IS_VISIBLE, "").strip()
    + ";\nconst checkMediaAndLinks = "
    + JS_CHECK_BROKEN_MEDIA_AND_LINKS.strip()
    + """;
const cfg = options || {};
const overflow = checkOverflow();
const contrast = checkContrast({ minRatio: cfg.minContrastRatio || 4.5 });
const inputBorders = checkInputBorders({ minRatio: 3.0 });
const siblingOverlap = checkSiblingOverlap();
const notifications = checkNotifications();
const mediaLinks = checkMediaAndLinks();
const occlusion = [];
for (const sel of (cfg.selectors || [])) {
  const res = checkUnoccluded({ xpaths: [], cssSelectors: [sel], avoidTexts: [], checkOcclusion: true });
  if (!res.ok) occlusion.push({ selector: sel, reason: res.reason, hitText: res.hitText || '' });
}
const isOk = overflow.isOk && contrast.isOk && inputBorders.isOk && siblingOverlap.isOk && notifications.isOk && mediaLinks.isOk && occlusion.length === 0;
return { isOk, overflow, contrast, inputBorders, siblingOverlap, notifications, mediaLinks, occlusion };
}
"""
)
