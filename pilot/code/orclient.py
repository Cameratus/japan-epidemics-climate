"""Minimal OpenRouter client with a hard in-code budget. Key read from ~/.env (never logged)."""
import json, os, time, urllib.request

def _key():
    for line in open(os.path.expanduser("~/.env")):
        if line.startswith("OPENROUTER_API_KEY="): return line.split("=", 1)[1].strip()
    raise RuntimeError("no key")

LEDGER = "/mnt/project-files/pilot/spend_ledger.jsonl"
BUDGET_USD = float(os.environ.get("PILOT_BUDGET_USD", "5.0"))   # in-code cap, below the 20 USD key limit

def spent():
    if not os.path.exists(LEDGER): return 0.0
    return sum(json.loads(l).get("cost", 0) or 0 for l in open(LEDGER))

def chat(model, messages, temperature=0, max_tokens=4000, tag="", reasoning_effort=None):
    if spent() >= BUDGET_USD: raise RuntimeError(f"budget {BUDGET_USD} USD reached")
    body = {"model": model, "messages": messages, "temperature": temperature, "max_tokens": max_tokens,
            "usage": {"include": True}}
    if reasoning_effort: body["reasoning"] = {"effort": reasoning_effort}
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {_key()}", "Content-Type": "application/json", "X-Title": "pilot"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=300) as r: d = json.load(r)
            break
        except Exception as e:
            if attempt == 2: raise
            time.sleep(5 * (attempt + 1))
    u = d.get("usage", {})
    with open(LEDGER, "a") as fh:
        fh.write(json.dumps({"t": time.time(), "model": model, "tag": tag, "prompt_tokens": u.get("prompt_tokens"),
                             "completion_tokens": u.get("completion_tokens"), "cost": u.get("cost")}) + "\n")
    return d["choices"][0]["message"]["content"], d
