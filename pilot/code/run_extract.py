"""Run prompt C (extractor) on a set of entries with one model. Usage: run_extract.py MODEL IDS_JSON OUT_JSONL"""
import json, sys, re, time
sys.path.insert(0, "/mnt/project-files/pilot/code")
from orclient import chat
P = "/mnt/project-files/pilot"
PROMPT_FILE, PROMPT_VER = f"{P}/prompts/JP-EPI-EXT_v0.1.txt", "JP-EPI-EXT v0.1"

def parse_json(t):
    t = t.strip()
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", t)
    try: return json.loads(t), None
    except Exception as e: return None, str(e)

def main(model, ids_file, out, effort=None):
    tmpl = open(PROMPT_FILE).read()
    fixed, _ = tmpl.split("{strona_tekst}")
    ids = json.load(open(ids_file))
    E = {e["entry_id"]: e for e in map(json.loads, open(f"{P}/step4/entries.jsonl"))}
    with open(out, "a") as fh:
        for i in ids:
            e = E[i]
            # fixed part first (cacheable), entry text last, exactly as stored
            msg = [{"role": "user", "content": fixed + e["input_text"]}]
            t0 = time.time()
            txt, raw = chat(model, msg, tag=f"C:{i}", max_tokens=16000, reasoning_effort=effort)
            fin = raw["choices"][0].get("finish_reason")
            data, err = parse_json(txt) if txt else (None, f"empty content, finish_reason={fin}")
            fh.write(json.dumps({"entry_id": i, "model": model, "prompt_wersja": PROMPT_VER, "input_text": e["input_text"],
                                 "raw": txt, "parsed": data, "parse_error": err, "secs": round(time.time() - t0, 1),
                                 "usage": raw.get("usage"), "finish_reason": fin, "max_tokens": 16000, "reasoning_effort": effort}, ensure_ascii=False) + "\n")
            fh.flush()
            print(i, "ok" if err is None else "PARSE_ERR", flush=True)

if __name__ == "__main__":
    main(*sys.argv[1:5])
