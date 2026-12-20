"""Brave Ask rail: real Chrome + UI-driven send, tee streamed response.

Duck-pattern port (see duckapi_duckai.py header): hand-calling chat endpoints
gets challenge-rejected because tokens are minted by the app's own send logic,
so we drive the real Brave Ask UI in system Chrome, let the app build its own
request, and tee the streamed response body (fallback: DOM text).
Mirrors rail_council.py evidence format: evidence/council/<stamp>/{reply,meta}.txt
"""
import asyncio
import json
import os
import time

from playwright.async_api import async_playwright

ASK_URL = os.getenv("BRAVE_ASK_URL", "https://search.brave.com/ask")
STAMP = os.getenv("COUNCIL_STAMP", "brave-test")
PROMPT_FILE = os.getenv("COUNCIL_PROMPT", "")
TIMEOUT = float(os.getenv("BRAVE_TIMEOUT", "240"))
REAL_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36"
)
COMPOSER_SELECTORS = ["textarea", "[contenteditable='true']", "div[role='textbox']", "input[type='text']"]


def parse_sse(body):
    out = []

    def walk(o):
        if isinstance(o, dict):
            for k in ("message", "text", "content", "delta", "token"):
                v = o.get(k)
                if isinstance(v, str):
                    out.append(v)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    for line in body.splitlines():
        line = line.strip()
        if not line.startswith("data:"):
            continue
        data = line[5:].strip()
        if data == "[DONE]":
            continue
        try:
            obj = json.loads(data)
        except Exception:
            continue
        walk(obj)
    return "".join(out)


async def main():
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    with open(os.path.join(repo_root, PROMPT_FILE), encoding="utf-8") as f:
        prompt = f.read()
    print("brave prompt_bytes=", len(prompt), "stamp=", STAMP, flush=True)
    seen_urls = []
    stream_texts = []
    pending = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="chrome", headless=True, args=["--no-sandbox"])
        page = await browser.new_page(user_agent=REAL_UA)

        def on_resp(resp):
            try:
                ct = resp.headers.get("content-type") or ""
                u = resp.url
                if "event-stream" in ct or "ndjson" in ct or "json" in ct:
                    if any(k in u for k in ("ask", "chat", "leo", "tap", "stream", "answer")):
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
            await page.wait_for_timeout(2000)
            for resp in list(pending):
                try:
                    body = await resp.text()
                except Exception:
                    continue
                txt = parse_sse(body)
                if txt:
                    stream_texts.append((resp.url.split("?")[0], txt))
                pending.remove(resp)
            joined = "".join(x[1] for x in stream_texts)
            dom = ""
            try:
                dom = await page.evaluate(
                    """() => {
                      const els = [...document.querySelectorAll('main *, [class*=answer] *, [class*=message] *')];
                      let best = '';
                      for (const e of els) { const t = e.innerText || ''; if (t.length > best.length && t.length < 30000) best = t; }
                      return best; }"""
                )
            except Exception:
                dom = ""
            cand = joined if len(joined) >= 40 else dom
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
    print("REPLY-OK len=", len(reply), flush=True)
    print(reply[:2000])


asyncio.run(main())
