"""Full pilot run: prompt C (or C-CTL for control scrolls) -> prompt D per record (separate call) -> grounding in code.
Usage: run_pipeline.py RUN_DIR [MODEL] [THREADS]. Resumable: skips entry_ids already in RUN_DIR/records.jsonl."""
import json, os, re, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "/mnt/project-files/pilot/code")
from orclient import chat, spent, BUDGET_USD
from grounding import check
P = "/mnt/project-files/pilot"
PROMPTS = {"EXT": (f"{P}/prompts/JP-EPI-EXT_v0.1.txt", "JP-EPI-EXT v0.1"),
           "CTL": (f"{P}/prompts/JP-EPI-EXT-CTL_v0.1.txt", "JP-EPI-EXT-CTL v0.1"),
           "VER": (f"{P}/prompts/JP-EPI-VER_v0.1.txt", "JP-EPI-VER v0.1")}
TPL = {k: open(v[0]).read() for k, v in PROMPTS.items()}
lock = threading.Lock()

def pj(t):
    if not t: return None, "empty"
    t = re.sub(r"^```(?:json)?\s*", "", t.strip())
    i = min([k for k in (t.find("{"), t.find("[")) if k >= 0], default=-1)
    if i < 0: return None, "no json"
    try: return json.JSONDecoder().raw_decode(t[i:])[0], None   # first JSON value; trailing text ignored but kept in raw
    except Exception as e: return None, str(e)[:200]

def records(p):
    if isinstance(p, list): return [x for x in p if isinstance(x, dict)]
    if isinstance(p, dict):
        if "wypis_verbatim" in p: return [p]
        for k in ("rekordy", "records", "wpisy"):
            if isinstance(p.get(k), list): return [x for x in p[k] if isinstance(x, dict)]
    return []

def process(e, model, out):
    kind = "EXT" if e["compilation"] == "fujikawa_1912" else "CTL"
    fixed = TPL[kind].split("{strona_tekst}")[0]
    txt, raw = chat(model, [{"role": "user", "content": fixed + e["input_text"]}], max_tokens=16000, tag=f"C:{e['entry_id']}")
    parsed, err = pj(txt)
    recs = records(parsed)
    res = []
    for n, rec in enumerate(recs):
        rec["prompt_wersja"] = PROMPTS[kind][1]          # recorded by code, not trusted from the model
        ver_in = TPL["VER"].replace("{rekord_json}", json.dumps(rec, ensure_ascii=False)).replace("{strona_tekst}", e["input_text"])
        vtxt, vraw = chat(model, [{"role": "user", "content": ver_in}], max_tokens=16000, tag=f"D:{e['entry_id']}:{n}")
        ver, verr = pj(vtxt)
        if isinstance(ver, list): ver = ver[0] if ver else None
        issues = check(rec, e["body_verbatim"], e["input_text"], e["year_structural"])
        res.append({"entry_id": e["entry_id"], "rec_no": n, "compilation": e["compilation"], "scroll": e["scroll"],
                    "year_structural": e["year_structural"], "layer": e["layer"], "record": rec,
                    "verifier": ver, "verifier_parse_error": verr, "raw_D": vtxt, "verifier_prompt": PROMPTS["VER"][1],
                    "grounding_issues": issues, "grounded": not issues, "model": model})
    with lock, open(out, "a") as fh:
        fh.write(json.dumps({"entry_id": e["entry_id"], "n_records": len(recs), "parse_error": err, "raw_C": txt,
                             "extractor_prompt": PROMPTS[kind][1], "results": res}, ensure_ascii=False) + "\n")
    return e["entry_id"], len(recs), err

def main(run_dir, model="anthropic/claude-haiku-5.5", threads=8):
    os.makedirs(run_dir, exist_ok=True); out = f"{run_dir}/records.jsonl"
    done = {json.loads(l)["entry_id"] for l in open(out)} if os.path.exists(out) else set()
    E = [e for e in map(json.loads, open(f"{P}/step4/entries.jsonl")) if e["entry_id"] not in done]
    print(f"todo {len(E)}, budget {BUDGET_USD}, spent {spent():.3f}", flush=True)
    t0 = time.time(); n = 0
    with ThreadPoolExecutor(int(threads)) as ex:
        for f in [ex.submit(process, e, model, out) for e in E]:
            try:
                i, k, err = f.result(); n += 1
                if n % 25 == 0: print(f"{n}/{len(E)} {time.time()-t0:.0f}s spent {spent():.3f}", flush=True)
            except Exception as ex_:
                print("ERR", repr(ex_)[:200], flush=True)
                if "budget" in str(ex_): break
    print("done", n, f"spent {spent():.3f}", flush=True)

if __name__ == "__main__":
    main(*sys.argv[1:])
