#!/usr/bin/env python3
"""Write llm_scope, scope_reason, category and provenance onto registry items.

Reads the classification CSV produced against main 5680e41. Uncertain rows become
non_llm. Keyword-inferred secondary labels listed in CORRECTIONS are replaced
where the registry name or description contradicts the guessed label. Does not
delete items. Domain (一级) is left as stored.
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "data" / "registry" / "registry.json"

# Obvious mismatches between the keyword guess and the entry's own name or description.
CORRECTIONS = {
    "healthqa-br": "医学知识与考试问答",
    "medqa": "医学知识与考试问答",
    "aa-briefcase": "专业知识工作与办公智能体",
    "apex-agents": "专业知识工作与办公智能体",
    "ebr-bench": "交互、游戏与实时智能体",
    "gaia": "通用助理与长程任务",
    "core-bench": "科研智能体",
    "paperbench": "科研智能体",
    "livebench-2": "通用助理与长程任务",
    "aqua-rat": "数学问题求解",
    "gsm8k": "数学问题求解",
    "mathqa": "数学问题求解",
    "gpt3-synthetic-tasks": "数学问题求解",
    "asdiv": "数学问题求解",
    "cmath": "数学问题求解",
    "numeracy": "数学问题求解",
    "mgsm": "数学问题求解",
    "livemathbench": "数学问题求解",
    "frontiermath-erdos": "数学发现与猜想",
    "proofbench": "定理证明与形式化数学",
    "code-migration": "代码编辑与迁移",
    "humanevalfix": "程序修复、测试与调试",
    "posttrainbench": "AI研发与大模型工程",
    "frontierswe": "软件工程与编码智能体",
    "mirrorcode": "软件工程与编码智能体",
    "programbench": "软件工程与编码智能体",
    "sre-bench": "性能优化与底层代码",
    "frontiercode": "软件工程与编码智能体",
    "codeforces": "代码生成与补全",
    "itbench": "软件工程与编码智能体",
    "kernelbench": "性能优化与底层代码",
    "kernelgen": "性能优化与底层代码",
    "livecodebench-pro": "代码生成与补全",
    "usaco": "代码生成与补全",
    "hy-gamedev": "代码生成与补全",
    "hy-gamelogic": "代码生成与补全",
    "drugdiscoverybench": "药物化学与药物研发",
    "medchembench": "药物化学与药物研发",
    "seechem": "化学多模态理解",
    "sciuniverse": "化学实验与实验室智能体",
    "agentic-honesty": "欺骗、对齐与监控",
    "gdm-dangerous-capabilities": "危险能力与双用途风险",
    "discrim-eval": "偏见与公平",
    "hateful-memes": "多模态与具身安全",
    "abc-bench": "危险能力与双用途风险",
    "frames": "检索增强生成（RAG）",
    "nollysenti": "综合知识与语言理解",
    "hellobench": "综合知识与语言理解",
    "long-horizon-execution": "综合知识与语言理解",
    "pisa": "综合知识与语言理解",
    "charm": "常识、文化与规范推理",
    "chess-puzzles": "逻辑、常识与谜题推理",
    "mme": "综合图像理解与视觉问答",
    "plotqa": "图表、文档与OCR",
}

LLM_REASON = "当前收录范围：评测大语言模型、多模态大模型、以大语言模型为骨干的智能体或音频语言模型。"


def load_csv(path: Path) -> dict[str, dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    out = {}
    for row in rows:
        item = {key.lstrip("\ufeff"): value for key, value in row.items()}
        out[item["id"]] = item
    return out


def reason_for(row: dict[str, str], scope: str) -> str:
    text = (row.get("reason") or "").strip()
    if scope == "llm":
        return LLM_REASON
    if row.get("llm_scope") == "待定":
        return f"从严不收录。{text}" if text else "从严不收录。名录信息不足以判定评测对象。"
    return text or "评测对象不是大语言模型。"


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("usage: apply_llm_scope.py CLASSIFICATION.csv")
    classified = load_csv(Path(sys.argv[1]))
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    items = registry["items"]
    if len(items) != len(classified):
        sys.exit(f"registry {len(items)} != csv {len(classified)}")
    changes = []
    missing_category = []
    for item in items:
        row = classified.get(item["id"])
        if row is None:
            sys.exit(f"missing classification for {item['id']}")
        if (item.get("domain") or "") != (row.get("domain") or ""):
            sys.exit(f"domain changed since classification: {item['id']}")
        raw = row.get("llm_scope") or ""
        scope = "llm" if raw == "LLM" else "non_llm"
        category = (row.get("proposed_secondary") or "").strip()
        basis = row.get("assignment_basis") or ""
        if scope == "llm" and item["id"] in CORRECTIONS:
            if "关键词" not in basis:
                sys.exit(f"correction target was not keyword-inferred: {item['id']}")
            new = CORRECTIONS[item["id"]]
            if new != category:
                changes.append((item["id"], item.get("domain"), category, new))
            category = new
        if scope != "llm":
            category = None
        elif not category or category.startswith("（"):
            missing_category.append(item["id"])
        rebuilt = {}
        for key, value in item.items():
            if key in {"llm_scope", "scope_reason", "category", "provenance"}:
                continue
            rebuilt[key] = value
            if key == "subdomain":
                rebuilt["llm_scope"] = scope
                rebuilt["scope_reason"] = reason_for(row, scope)
                rebuilt["category"] = category
                rebuilt["provenance"] = (row.get("provenance") or "").strip() or None
        if "subdomain" not in item:
            rebuilt["llm_scope"] = scope
            rebuilt["scope_reason"] = reason_for(row, scope)
            rebuilt["category"] = category
            rebuilt["provenance"] = (row.get("provenance") or "").strip() or None
        item.clear()
        item.update(rebuilt)
    if missing_category:
        sys.exit(f"llm entries missing category: {missing_category[:10]}")
    unused = sorted(set(CORRECTIONS) - {item["id"] for item in items})
    if unused:
        sys.exit(f"unknown correction ids: {unused}")
    registry["count"] = len(items)
    REGISTRY.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    scopes = Counter(item["llm_scope"] for item in items)
    by_domain = Counter((item.get("domain") or "（空）", item["llm_scope"]) for item in items)
    print(json.dumps({"scopes": scopes, "corrections": len(changes)}, ensure_ascii=False))
    for domain, scope in sorted(by_domain):
        print(f"{domain}\t{scope}\t{by_domain[(domain, scope)]}")
    print("--- corrections ---")
    for row in changes:
        print("\t".join(row))


if __name__ == "__main__":
    main()
