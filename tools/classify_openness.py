"""Grade each dossier's openness from the access fields it already records.

  python tools/classify_openness.py run   --work W [--batch 25] [--jobs 7] [--model haiku]
  python tools/classify_openness.py apply --work W

`run` sends the access fields of every dossier (license, code, dataset, public/hidden split,
official scripts) to a model in batches, with no tools, and saves one answer file per batch.
`apply` writes the grade into basic_info.openness, only where none is recorded yet or it is still pending. The grade cites the sources of the fields
it was read from, so the evidence stays in those fields and is not copied.
"""
import argparse, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import fill_dossiers as fd  # noqa: E402

FIELDS = [("basic_info", "license"), ("basic_info", "code_url"), ("basic_info", "dataset_url"),
          ("data_format", "public_hidden_split"), ("evaluation", "official_scripts")]
LEVELS = {"完全公开": "Fully open", "申请后可获取": "Open on request", "部分公开": "Partly open",
          "不公开": "Not public", "待核实": "Unverified"}
RULES = """Grade how openly each benchmark below can be obtained, from its recorded fields only.
Answer with exactly one of these Chinese labels per benchmark:
完全公开: every task and its reference answer (or the grader) used for official scores can be downloaded directly.
申请后可获取: the full data needs registration, an application, a signed agreement or other approval.
部分公开: only part is public (a dev set, samples, a lite version, or the questions with hidden answers), and some tasks or answers used for official scores are withheld.
不公开: the tasks cannot be obtained; only a paper, blog post or results exist.
待核实: the fields are 待核实 or too vague to decide.
A broken or unreachable link with a stated release still counts as released. Ignore anything not stated in the fields.
Reply with only a JSON object mapping id to label, no other text."""


def dossier(bid: str) -> dict:
  return json.loads((ROOT / "data/benchmarks" / f"{bid}.json").read_text(encoding="utf-8"))


def brief(bid: str) -> dict:
  d = dossier(bid)
  out = {"name": d["basic_info"]["name"]["value"]}
  for sec, key in FIELDS:
    field = d[sec][key]
    out[key] = field.get("status") or field.get("value")
  return out


def run_batch(n: int, ids: list[str], work: Path, model: str) -> str:
  out = work / "out" / f"batch{n}.json"
  if out.exists():
    return f"batch{n}: already done"
  prompt = RULES + "\n\n" + json.dumps({i: brief(i) for i in ids}, ensure_ascii=False, indent=1)
  cmd = ["claude", "-p", "--model", model, "--effort", "high", "--output-format", "json", "--tools", "",
         "--no-session-persistence", "--strict-mcp-config"]
  res = subprocess.run(cmd, input=prompt, text=True, encoding="utf-8", capture_output=True, timeout=900,
                       shell=(os.name == "nt"))
  (work / "logs" / f"batch{n}.log").write_text(res.stdout + res.stderr, encoding="utf-8")
  try:
    text = json.loads(res.stdout)["result"]
    ans = json.loads(text[text.index("{"):text.rindex("}") + 1])
  except (ValueError, KeyError) as err:
    return f"batch{n}: unreadable answer ({err})"
  out.write_text(json.dumps(ans, ensure_ascii=False, indent=1), encoding="utf-8")
  return f"batch{n}: {len(ans)} graded"


def run(args) -> None:
  work = Path(args.work)
  (work / "out").mkdir(parents=True, exist_ok=True)
  (work / "logs").mkdir(exist_ok=True)
  ids = sorted(p.stem for p in (ROOT / "data/benchmarks").glob("*.json"))
  batches = [ids[i:i + args.batch] for i in range(0, len(ids), args.batch)]
  with ThreadPoolExecutor(args.jobs) as pool:
    for line in pool.map(lambda nb: run_batch(nb[0], nb[1], work, args.model), enumerate(batches)):
      print(line, flush=True)


def apply(args) -> None:
  answers = {}
  for f in sorted((Path(args.work) / "out").glob("batch*.json")):
    answers.update(json.loads(f.read_text(encoding="utf-8")))
  lex = json.loads((ROOT / "data/en/lexicon.json").read_text(encoding="utf-8"))
  for zh, en in LEVELS.items():
    lex.setdefault(zh, en)
  bad, counts = [], {}
  for p in sorted((ROOT / "data/benchmarks").glob("*.json")):
    level = answers.get(p.stem)
    if level not in LEVELS:
      bad.append(f"{p.stem}: {level!r}")
      continue
    d = dossier(p.stem)
    kept = d["basic_info"].get("openness")
    if kept and (kept.get("note") or kept.get("status") != "待核实"):
      counts[kept["value"]] = counts.get(kept["value"], 0) + 1
      continue  # already graded, or checked by hand with a note: never overwrite
    sources, seen = [], set()
    for sec, key in FIELDS:
      for src in d[sec][key].get("sources", []):
        if src["url"] not in seen:
          seen.add(src["url"])
          sources.append(src)
    field = {"value": level, "sources": sources[:4]}
    if level == "待核实":
      field["status"] = "待核实"
    info = d["basic_info"]
    keys = list(info)
    info["openness"] = field
    order = keys if "openness" in keys else keys[:keys.index("license") + 1] + ["openness"] + keys[keys.index("license") + 1:]
    d["basic_info"] = {k: info[k] for k in order}
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    fd.write_pages(p.stem, d, lex)
    counts[level] = counts.get(level, 0) + 1
  (ROOT / "data/en/lexicon.json").write_text(json.dumps(lex, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
  print(counts)
  if bad:
    print("not graded:", *bad, sep="\n  ")


if __name__ == "__main__":
  ap = argparse.ArgumentParser()
  ap.add_argument("cmd", choices=["run", "apply"])
  ap.add_argument("--work", required=True)
  ap.add_argument("--batch", type=int, default=25)
  ap.add_argument("--jobs", type=int, default=7)
  ap.add_argument("--model", default="haiku")
  a = ap.parse_args()
  run(a) if a.cmd == "run" else apply(a)
