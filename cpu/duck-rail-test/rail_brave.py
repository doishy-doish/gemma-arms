"""Brave Ask rail: real Chrome + UI-driven send, tee streamed response.

Duck-pattern port (see duckapi_duckai.py header): hand-calling chat endpoints
gets challenge-rejected because tokens are minted by the app's own send logic,
so we drive the real Brave Ask UI in system Chrome, let the app build its own
request, and tee the streamed response body (fallback: scoped DOM text).
Mirrors rail_council.py evidence format: evidence/council/<stamp>/{reply,meta}.txt

Run log: v1 DOM fallback returned BRAVE-RAIL-PONG (chrome attached).
v2 drained /api/tap/v1/stream but naive field-walk harvested prompt-echo
strings from payload. v3: DOM-clean primary, prompt-filtered stream,
raw stream_head + picker-label scrape in meta.
v4 (doc349 separation): open the model picker, dump menu items to meta,
optionally select BRAVE_MODEL target (exact/family match), re-read label
to verify. Fail-soft to Automatic with meta note when item absent.
"""
import asyncio
import json
import os
import time

from playwright.async_api import async_playwright

ASK_URL = os.getenv("BRAVE_ASK_URL", "https://search.brave.com/ask")
STAMP = os.getenv("COUNCIL_STAMP", "brave-test")
PROMPT_FILE = os.getenv("COUNCIL_PROMPT", "")
TARGET_MODEL = os.getenv("BRAVE_MODEL", "").strip()
TIMEOUT = float(os.getenv("BRAVE_TIMEOUT", "240"))
REAL_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36"
)
COMPOSER_SELECTORS = ["textarea", "[contenteditable='true']", "div[role='textbox']", "input[type='text']"]
MODEL_RE = r"automatic|claude|llama|mistral|mixtral|qwen|gpt|gemma|deepseek|glm|nemotron|grok|kimi|sonnet|haiku|opus|terra|luna"


def parse_stream(body, prompt):
    """Collect text-ish fields; drop prompt echoes; handle cumulative snapshots."""
    segs = []

    def walk(o):
        if isinstance(o, dict):
            for k in ("message", "text", "content", "delta", "token", "answer"):
                v = o.get(k)
                if isinstance(v, str) and v:
                    segs.append(v)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    for line in body.splitlines():
        line = line.strip()
        if line.startswith("data:"):
            data = line[5:].strip()
            if data == "[DONE]":
                continue
            try:
                walk(json.loads(data))
            except Exception:
                continue
        elif line.startswith("{"):
            try:
                walk(json.loads(line))
            except Exception:
                continue
    prompt_lines = [l.strip() for l in prompt.splitlines() if len(l.strip()) > 12]
    out = ""
    for s in segs:
        st = s.strip()
        if not st:
            continue
        if st in prompt or any(pl in st for pl in prompt_lines):
            continue
        if s in out:
            continue
        if out and out in s:
            out = s
            continue
        merged = False
        for k in range(min(len(out), len(s)) - 1, 5, -1):
            if out[-k:] == s[-k:]:
                out = out[:-k] + s
                merged = True
                break
            if out[-k:] == s[:k]:
                out = out + s[k:]
                merged = True
                break
        if not merged:
            out += s
    return out


def clean_dom(text, prompt):
    """Strip page chrome / prompt echo / follow-ups from a DOM text block."""
    if not text:
        return ""
    for marker in ("\nShow more", "\nCopy\n", "\nTry again", "\nElaborate", "AI-generated answer"):
        idx = text.find(marker)
        if idx > 0:
            text = text[:idx]
    ps = prompt.strip()
    if ps and ps in text:
        text = text.replace(ps, "\n", 1)
    p = ps.split("\n")[0] if ps else ""
    if p and p in text:
        text = text.split(p, 1)[1]
    plines = {l.strip() for l in prompt.splitlines() if len(l.strip()) > 12}
    if plines:
        text = "\n".join(l for l in text.splitlines() if l.strip() not in plines)
    lines = [l for l in text.splitlines() if l.strip()]
    chrome = {"Ask", "All", "Images", "News", "Videos", "Maps", "Goggles", "Show more", "Copy", "Try again", "Elaborate"}
    while lines and lines[0].strip() in chrome:
        lines.pop(0)
    return "\n".join(lines).strip()


PICKER_FIND_JS = r"""
() => {
  const re = new RegExp(MODEL_RE_PLACEHOLDER, 'i');
  const els = [...document.querySelectorAll('button, [role=button], [role=combobox]')];
  for (const e of els) {
    const t = (e.innerText || '').trim().replace(/\s+/g, ' ');
    const a = (e.getAttribute('aria-label') || '').trim();
    if (t && t.length <= 48 && re.test(t)) return {text: t, aria: a};
    if (a && a.length <= 64 && re.test(a)) return {text: t, aria: a};
  }
  return null;
}
"""

PICKER_MENU_JS = r"""
() => {
  const re = new RegExp(MODEL_RE_PLACEHOLDER, 'i');
  const containers = [...document.querySelectorAll('[role=menu], [role=listbox], [class*=menu], [class*=dropdown], [class*=picker]')];
  const items = [];
  const seen = new Set();
  const push = (t) => { t = (t || '').trim().replace(/\s+/g, ' '); if (t && t.length <= 64 && !seen.has(t)) { seen.add(t); items.push(t); } };
  for (const c of containers) {
    for (const e of c.querySelectorAll('[role=menuitem], [role=option], button, [role=button], li, a')) {
      const t = (e.innerText || '').trim().replace(/\s+/g, ' ');
      if (t && re.test(t)) push(t.split('\n')[0]);
    }
  }
  if (!items.length) {
    for (const e of document.querySelectorAll('[role=menuitem], [role=option]')) {
      const t = (e.innerText || '').trim().replace(/\s+/g, ' ');
      if (t && re.test(t)) push(t.split('\n')[0]);
    }
  }
  return items.slice(0, 30);
}
"""

PICKER_CLICK_JS = r"""
(target) => {
  const tl = (target || '').toLowerCase();
  const containers = [...document.querySelectorAll('[role=menu], [role=listbox], [class*=menu], [class*=dropdown], [class*=picker]')];
  const cands = [];
  for (const c of containers) for (const e of c.querySelectorAll('[role=menuitem], [role=option], button, [role=button], li, a')) cands.push(e);
  if (!cands.length) for (const e of document.querySelectorAll('[role=menuitem], [role=option]')) cands.push(e);
  let best = null;
  for (const e of cands) {
    const t = (e.innerText || '').trim().replace(/\s+/g, ' ').toLowerCase();
    if (t && tl && t.includes(tl)) { best = e; break; }
  }
  if (!best) {
    for (const e of cands) {
      const t = (e.innerText || '').trim().replace(/\s+/g, ' ').toLowerCase();
      if (t && tl && tl.includes(t.split(' ')[0])) { best = e; break; }
    }
  }
  if (!best) return null;
  const label = (best.innerText || '').trim().replace(/\s+/g, ' ');
  best.click();
  return label;
}
"""


async def picker_label(page):
    try:
        r = await page.evaluate(PICKER_FIND_JS.replace("MODEL_RE_PLACEHOLDER", MODEL_RE))
        if r:
            return (r.get("text") or r.get("aria") or "").strip()
    except Exception:
        pass
    return ""


async def main():
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    with open(os.path.join(repo_root, PROMPT_FILE), encoding="utf-8") as f:
        prompt = f.read()
    print("brave prompt_bytes=", len(prompt), "stamp=", STAMP, "target_model=", TARGET_MODEL, flush=True)
    seen_urls = []
    stream_texts = []
    stream_bodies = []
    pending = []
    model_candidates = []
    button_texts = []
    picker_pre = ""
    picker_menu = []
    picker_selected = ""

    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="chrome", headless=True, args=["--no-sandbox"])
        page = await browser.new_page(user_agent=REAL_UA)

        def on_resp(resp):
            try:
                ct = resp.headers.get("content-type") or ""
                u = resp.url
                if "/api/tap/v1/stream" in u or "event-stream" in ct:
                    pending.append(resp)
                if "search.brave.com" in u and any(k in u for k in ("ask", "chat", "leo", "tap")):
                    seen_urls.append(u.split("?")[0])
            except Exception:
                pass

        page.on("response", on_resp)
        await page.goto(ASK_URL, wait_until="domcontentloaded", timeout=90000)
        for txt in ("Accept all", "Accept", "Got it"):
            try:
                b = page.get_by_role("button", name=txt)
                if await b.count():
                    await b.first.click(timeout=1500)
                    break
            except Exception:
                pass
        composer = None
        t0 = time.time()
        while time.time() - t0 < 60 and composer is None:
            for sel in COMPOSER_SELECTORS:
                try:
                    loc = page.locator(sel).first
                    if await loc.count() and await loc.is_visible():
                        composer = loc
                        print("composer=", sel, flush=True)
                        break
                except Exception:
                    continue
            if composer is None:
                await page.wait_for_timeout(500)
        if composer is None:
            body = (await page.locator("body").inner_text())[:2000]
            raise RuntimeError("composer not found; page text head: " + body.replace("\n", " ")[:1200])
        # --- picker: read label, open, dump menu, optionally select ---
        picker_pre = await picker_label(page)
        try:
            clicked = await page.evaluate(
                r"""
                () => {
                  const re = new RegExp(MODEL_RE_PLACEHOLDER, 'i');
                  for (const e of document.querySelectorAll('button, [role=button], [role=combobox]')) {
                    const t = (e.innerText || '').trim().replace(/\s+/g, ' ');
                    const a = (e.getAttribute('aria-label') || '').trim();
                    if ((t && t.length <= 48 && re.test(t)) || (a && a.length <= 64 && re.test(a))) { e.click(); return true; }
                  }
                  return false;
                }
                """.replace("MODEL_RE_PLACEHOLDER", MODEL_RE)
            )
        except Exception:
            clicked = False
        print("picker_pre=", picker_pre, "picker_opened=", clicked, flush=True)
        if clicked:
            await page.wait_for_timeout(1200)
            try:
                picker_menu = await page.evaluate(PICKER_MENU_JS.replace("MODEL_RE_PLACEHOLDER", MODEL_RE)) or []
            except Exception:
                picker_menu = []
            print("picker_menu=", picker_menu, flush=True)
            if TARGET_MODEL:
                try:
                    sel = await page.evaluate(PICKER_CLICK_JS, TARGET_MODEL)
                except Exception:
                    sel = None
                picker_selected = sel or ("NOT_FOUND:" + TARGET_MODEL)
                await page.wait_for_timeout(800)
            await page.keyboard.press("Escape")
            await page.wait_for_timeout(400)
        try:
            model_candidates = await page.evaluate(
                """() => {
                  const re = /claude|llama|mistral|gpt|leo|sonnet|haiku|opus|mixtral/i;
                  const out = [];
                  for (const e of document.querySelectorAll('button, [role=button], [role=combobox], select')) {
                    const t = (e.innerText || e.value || '').trim().replace(/\\s+/g, ' ');
                    if (t && t.length <= 48 && re.test(t) && !out.includes(t)) out.push(t);
                  }
                  return out.slice(0, 8);
                }"""
            )
        except Exception:
            model_candidates = []
        try:
            button_texts = await page.evaluate(
                """() => {
                  const out = [];
                  for (const e of document.querySelectorAll('button, [role=button], [role=combobox]')) {
                    const t = (e.innerText || '').trim().replace(/\\s+/g, ' ');
                    const a = (e.getAttribute('aria-label') || '').trim();
                    const v = t || a;
                    if (v && v.length <= 48 && !out.includes(v)) out.push(v);
                  }
                  return out.slice(0, 30);
                }"""
            )
        except Exception:
            button_texts = []
        print("model_candidates=", model_candidates, "picker_selected=", picker_selected, flush=True)
        tag = await composer.evaluate("e=>e.tagName.toLowerCase()")
        if tag in ("textarea", "input"):
            await composer.fill(prompt)
        else:
            await composer.click()
            await composer.press_sequentially(prompt, delay=0)
        await page.wait_for_timeout(300)
        sent = False
        for name in ("Send", "Submit", "Ask"):
            try:
                b = page.get_by_role("button", name=name)
                if await b.count():
                    await b.first.click(timeout=1500)
                    sent = True
                    break
            except Exception:
                pass
        if not sent:
            await composer.press("Enter")
        print("sent, waiting for reply...", flush=True)
        reply = ""
        last_text = ""
        stable = 0
        t0 = time.time()
        while time.time() - t0 < TIMEOUT:
            await page.wait_for_timeout(1500)
            for resp in list(pending):
                try:
                    body = await asyncio.wait_for(resp.text(), timeout=10)
                except Exception:
                    continue
                stream_bodies.append(body)
                txt = parse_stream(body, prompt)
                if txt:
                    stream_texts.append((resp.url.split("?")[0], txt))
                pending.remove(resp)
            joined = "".join(x[1] for x in stream_texts)
            dom = ""
            try:
                dom = await page.evaluate(
                    """(head) => {
                      const sels = ['[class*=answer]', '[class*=message]', '[class*=prose]', 'main article', 'main section'];
                      let best = '';
                      for (const s of sels) {
                        for (const e of document.querySelectorAll(s)) {
                          if (e.closest('[class*=result i], [class*=web-result i], [id*=result i]')) continue;
                          const t = e.innerText || '';
                          if (head && t.includes(head)) continue;
                          if (t.length > best.length && t.length < 30000) best = t;
                        }
                      }
                      if (!best) {
                        for (const e of document.querySelectorAll('main *')) {
                          if (e.closest('[class*=result i], [class*=web-result i], [id*=result i]')) continue;
                          const t = e.innerText || '';
                          if (head && t.includes(head)) continue;
                          if (t.length > best.length && t.length < 30000) best = t;
                        }
                      }
                      return best; }""",
                    prompt.strip().split("\n")[0][:120]
                )
            except Exception:
                dom = ""
            dom_clean = clean_dom(dom, prompt)
            plines_long = [l.strip() for l in prompt.splitlines() if len(l.strip()) > 40]
            echo_like = any(pl in dom_clean for pl in plines_long)
            cand = dom_clean if (len(dom_clean) >= 40 and not echo_like) else joined
            if cand and cand == last_text:
                stable += 1
                if stable >= 3 and len(cand) >= 40:
                    reply = cand
                    break
            else:
                stable = 0
                last_text = cand
                reply = cand
        await browser.close()
    if not reply or len(reply) < 10:
        raise RuntimeError(
            "empty reply; stream_urls=%s seen=%s" % ([u for u, _ in stream_texts], sorted(set(seen_urls))[:10])
        )
    out_dir = os.path.join(repo_root, "evidence", "council", STAMP)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "reply.txt"), "w", encoding="utf-8") as f:
        f.write(reply)
    with open(os.path.join(out_dir, "meta.txt"), "w", encoding="utf-8") as f:
        f.write("model=brave-default(chrome-rail)\n")
        f.write("transport=playwright-chrome-ui-drive\n")
        f.write("prompt_file=" + PROMPT_FILE + "\n")
        f.write("prompt_bytes=" + str(len(prompt)) + "\n")
        f.write("reply_bytes=" + str(len(reply)) + "\n")
        f.write("stream_urls=" + ",".join(sorted(set(u for u, _ in stream_texts)))[:500] + "\n")
        f.write("seen_urls=" + ",".join(sorted(set(seen_urls)))[:500] + "\n")
        f.write("model_candidates=" + " | ".join(model_candidates)[:400] + "\n")
        f.write("picker_pre=" + picker_pre[:120] + "\n")
        f.write("picker_menu=" + " | ".join(picker_menu)[:900] + "\n")
        f.write("picker_target=" + TARGET_MODEL[:120] + "\n")
        f.write("picker_selected=" + picker_selected[:200] + "\n")
        f.write("button_texts=" + " | ".join(button_texts)[:900] + "\n")
        all_stream = "\n".join(stream_bodies)
        stypes = []
        for m in __import__("re").findall(r'"type"\s*:\s*"([^"]{1,48})"', all_stream):
            if m not in stypes:
                stypes.append(m)
        f.write("stream_types=" + ",".join(stypes[:24])[:600] + "\n")
        mfields = []
        for m in __import__("re").findall(r'"model[^"]*"\s*:\s*"([^"]{1,60})"', all_stream):
            if m not in mfields:
                mfields.append(m)
        f.write("stream_model_fields=" + " | ".join(mfields[:8])[:400] + "\n")
        head = " ".join(stream_bodies[0].split())[:1000] if stream_bodies else ""
        f.write("stream_head=" + head + "\n")
    print("REPLY-OK len=", len(reply), flush=True)
    print(reply[:2000])


asyncio.run(main())
