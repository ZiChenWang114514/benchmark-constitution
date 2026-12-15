#!/usr/bin/env python3
"""Fill unverified dossier fields from official release pages, in Chinese and English.

  python tools/fill_dossiers.py run   --work DIR [--ids a,b] [--jobs 8] [--model haiku]
  python tools/fill_dossiers.py merge --work DIR [--ids a,b]

`run` starts one headless Claude Code worker per benchmark (prompt in tools/fill_prompt.md).
Each worker reads the release pages and writes DIR/out/<id>.json. `merge` checks every
answer and writes only fields that are still 待核实: data/benchmarks/<id>.json, the English
lexicon and both content pages. Verified fields are never overwritten.
"""
from __future__ import annotations
import argparse, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import intake_one as io  # noqa: E402  (labels and page writer)

CJK = re.compile(r"[一-鿿]")
SECTIONS = [k for k in io.ZH_LABELS]
# Fields a worker cannot fill from a web page; the merge step sets checked_at itself.
SKIP = {"latest_status.checked_at", "original_files.sha256", "original_files.pdf_bytes", "original_files.drive_folder"}
NOT_DISCLOSED = ("未公开", "Not disclosed")
# Same list the site build checks: a value that would fail the build is refused here.
BANNED = [(re.compile(p), label) for p, label in
          json.loads((ROOT / "site/scripts/banned-markers.json").read_text(encoding="utf-8"))["markers"]]


def pending(value, field) -> bool:
  return field.get("status") == "待核实" or (isinstance(value, str) and value.startswith("待核实"))


def task_for(bid: str) -> dict:
  d = json.loads((ROOT / "data/benchmarks" / f"{bid}.json").read_text(encoding="utf-8"))
  todo, known = {}, {}
  for sec in SECTIONS:
    labels = dict(io.ZH_LABELS[sec][1])
    for key, field in d[sec].items():
      path = f"{sec}.{key}"
      if path in SKIP:
        continue
      if pending(field["value"], field):
        todo[path] = labels.get(key, key)
      else:
        known[path] = io.fmt_val(field["value"])
  return {"id": bid, "todo": todo, "known": known}


def run_one(bid: str, work: Path, model: str) -> str:
  task = task_for(bid)
  if not task["todo"]:
    return f"{bid}: nothing to fill"
  out = work / "out" / f"{bid}.json"
  if out.exists():
    return f"{bid}: already done"
  (work / "tasks").mkdir(parents=True, exist_ok=True)
  (work / "logs").mkdir(parents=True, exist_ok=True)
  (work / "out").mkdir(parents=True, exist_ok=True)
  task_path = work / "tasks" / f"{bid}.json"
  task_path.write_text(json.dumps(task, ensure_ascii=False, indent=1), encoding="utf-8")
  prompt = (ROOT / "tools/fill_prompt.md").read_text(encoding="utf-8")
  for a, b in {"{ID}": bid, "{DOSSIER}": str(ROOT / "data/benchmarks" / f"{bid}.json"),
               "{TASK}": str(task_path), "{OUT}": str(out)}.items():
    prompt = prompt.replace(a, b)
  cmd = ["claude", "-p", "--model", model, "--effort", "high", "--output-format", "json", "--permission-mode", "acceptEdits",
         "--allowedTools", "WebFetch", "WebSearch", "Read", "Write",
         "--add-dir", str(ROOT), "--add-dir", str(work), "--no-session-persistence", "--strict-mcp-config"]
  with open(work / "logs" / f"{bid}.log", "w", encoding="utf-8") as log:
    try:
      subprocess.run(cmd, input=prompt, text=True, encoding="utf-8", stdout=log, stderr=subprocess.STDOUT,
                     cwd=work / "out", timeout=1500, shell=(os.name == "nt"))
    except subprocess.TimeoutExpired:
      return f"{bid}: timeout"
  return f"{bid}: {'ok' if out.exists() else 'no output'}"


def check_answer(bid: str, ans: dict, todo: dict) -> tuple[dict, list[str]]:
  good, errors = {}, []
  for path, f in (ans.get("fields") or {}).items():
    zh, en, src = str(f.get("zh", "")).strip(), str(f.get("en", "")).strip(), f.get("sources") or []
    why = []
    if path not in todo: why.append("not a pending field")
    if not zh or not en: why.append("empty value")
    if CJK.search(en): why.append("Chinese in en")
    if "·" in zh + en or "「" in zh or "」" in zh: why.append("banned punctuation")
    if zh.startswith("待核实"): why.append("still unverified")
    hits = [label for pat, label in BANNED if pat.search(" ".join([zh, en, *map(str, src)]))]
    if hits: why.append("banned marker " + "/".join(hits))
    src = [u for u in src if isinstance(u, str) and re.match(r"https?://\S+$", u)]
    if not src: why.append("no source url")
    if why:
      errors.append(f"{bid} {path}: {', '.join(why)}")
      continue
    disclosed = zh not in NOT_DISCLOSED and f.get("status") != "未公开"
    good[path] = {"zh": zh if disclosed else "未公开", "en": en if disclosed else "Not disclosed",
                  "sources": src[:5], "status": None if disclosed else "未公开"}
  return good, errors


def merge(work: Path, ids: list[str], acc: str) -> None:
  lex_path = ROOT / "data/en/lexicon.json"
  lex = json.loads(lex_path.read_text(encoding="utf-8"))
  all_errors, filled_total = [], 0
  for bid in ids:
    out = work / "out" / f"{bid}.json"
    if not out.exists():
      continue
    try:
      ans = json.loads(out.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
      all_errors.append(f"{bid}: bad JSON {e}")
      continue
    good, errors = check_answer(bid, ans, task_for(bid)["todo"])
    all_errors += errors
    if not good:
      continue
    jpath = ROOT / "data/benchmarks" / f"{bid}.json"
    d = json.loads(jpath.read_text(encoding="utf-8"))
    for path, f in good.items():
      sec, key = path.split(".", 1)
      field = {"value": f["zh"], "sources": [{"url": u, "accessed": acc} for u in f["sources"]]}
      if f["status"]:
        field["status"] = f["status"]
      d[sec][key] = field
      if CJK.search(f["zh"]):
        lex[f["zh"]] = f["en"]
    n = len(good)
    filled_total += n
    first = next(iter(good.values()))["sources"]
    d["latest_status"]["checked_at"] = {"value": acc, "sources": [{"url": u, "accessed": acc} for u in first]}
    change_zh, change_en = f"按官方发布页补全 {n} 个字段", f"Filled {n} fields from the official release pages"
    lex[change_zh] = change_en
    log = d["changelog"]["value"] if isinstance(d["changelog"]["value"], list) else []
    log.append({"date": acc, "change": change_zh})
    d["changelog"]["value"] = log
    jpath.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_pages(bid, d, lex)
  lex_path.write_text(json.dumps(lex, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
  print(f"filled {filled_total} fields in {len(ids)} dossiers; {len(all_errors)} answers rejected")
  for e in all_errors:
    print("  rejected:", e)


def hand_written(path: Path) -> bool:
  """Curated pages start with a '> Benchmark Constitution' note; the template never writes one."""
  if not path.exists():
    return False
  head = path.read_text(encoding="utf-8").split("\n", 4)[:4]
  return any(line.startswith("> ") for line in head)


def write_pages(bid: str, d: dict, lex: dict) -> None:
  # The site renders dossiers from JSON; these pages are repository copies. Keep curated ones as they are.
  if hand_written(ROOT / "content/benchmarks" / f"{bid}.md"):
    return
  index = json.loads((ROOT / "data/index.json").read_text(encoding="utf-8"))
  entry = next((b for b in index["benchmarks"] if b["id"] == bid), {})
  name = io.fmt_val(d["basic_info"]["name"]["value"])
  summary = entry.get("summary", "")
  log_zh = "；".join(f"{x['date']}：{x['change']}" for x in d["changelog"]["value"])
  log_en = "; ".join(f"{x['date']}: {lex.get(x['change'], x['change'])}" for x in d["changelog"]["value"])
  io.write_md(ROOT / "content/benchmarks" / f"{bid}.md", name, summary, d, io.ZH_LABELS, changelog_line=log_zh + "。")
  en_values = {}
  for sec in SECTIONS:
    for key, field in d[sec].items():
      zh = io.fmt_val(field["value"])
      en_values[key] = lex.get(zh, zh)
  en_name = name if not CJK.search(name) else lex.get(name, name)
  io.write_md(ROOT / "content/en/benchmarks" / f"{bid}.md", en_name, lex.get(summary, summary), d, io.EN_LABELS,
              en_values=en_values, prefix="Sources", changelog_line=log_en + ".")


def main() -> None:
  ap = argparse.ArgumentParser()
  ap.add_argument("cmd", choices=["run", "merge"])
  ap.add_argument("--work", required=True, type=Path)
  ap.add_argument("--ids", default="")
  ap.add_argument("--jobs", type=int, default=8)
  ap.add_argument("--model", default="haiku")
  ap.add_argument("--acc", default=os.environ.get("BC_ACC", io.ACC))
  a = ap.parse_args()
  ids = [x for x in a.ids.split(",") if x] or sorted(p.stem for p in (ROOT / "data/benchmarks").glob("*.json"))
  if a.cmd == "run":
    with ThreadPoolExecutor(a.jobs) as pool:
      for line in pool.map(lambda b: run_one(b, a.work, a.model), ids):
        print(line, flush=True)
  else:
    merge(a.work, ids, a.acc)


if __name__ == "__main__":
  main()
