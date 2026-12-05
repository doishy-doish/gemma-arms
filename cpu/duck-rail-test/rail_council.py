import asyncio, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
from duckapi_duckai import DuckAISession

async def main():
    model = os.getenv("COUNCIL_MODEL", "tinfoil/gemma4-31b")
    reasoning = os.getenv("COUNCIL_REASONING", "low")
    tools = os.getenv("COUNCIL_TOOLS", "true")
    prompt_rel = os.getenv("COUNCIL_PROMPT", "scratch/duck-council-luna.md")
    stamp = os.getenv("COUNCIL_STAMP", "council-r1-luna")
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    prompt_path = os.path.join(repo_root, prompt_rel)
    with open(prompt_path, encoding="utf-8") as f:
        prompt = f.read()
    print("council model=", model, "reasoning=", reasoning, "tools=", tools, "prompt_bytes=", len(prompt), "stamp=", stamp)
    s = DuckAISession(model=model, timeout=300.0)
    rewrite = {"model": model}
    if reasoning and reasoning != "none":
        rewrite["reasoningEffort"] = reasoning
    if tools.lower() in ("1", "true", "yes", "on"):
        rewrite["canUseTools"] = True
    try:
        reply = await s.send(prompt, rewrite=rewrite)
        print("REPLY-OK len=", len(reply))
        print(reply[:2000])
        out_dir = os.path.join(repo_root, "evidence", "council", stamp)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "reply.txt"), "w", encoding="utf-8") as f:
            f.write(reply)
        with open(os.path.join(out_dir, "meta.txt"), "w", encoding="utf-8") as f:
            f.write("model=" + model + "\n")
            f.write("reasoning=" + reasoning + "\n")
            f.write("tools=" + tools + "\n")
            f.write("prompt_file=" + prompt_rel + "\n")
            f.write("prompt_bytes=" + str(len(prompt)) + "\n")
            f.write("reply_bytes=" + str(len(reply)) + "\n")
    finally:
        await s.close()

asyncio.run(main())
