#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""导出「当前刷题本」的 JSON 归档。

读取 question-bank/刷题.html 里的 const DATA（即当前生效的题库：真题 + 教师题），
逐字写入 question-bank/current-question-bank.json，并附上数量统计。

用法：
    python3 scripts/export_current_bank.py
"""
import json
import os
import sys
from collections import Counter
from datetime import datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML = os.path.join(BASE, "question-bank", "刷题.html")
OUT = os.path.join(BASE, "question-bank", "current-question-bank.json")


def load_data(path=HTML):
    s = open(path, encoding="utf-8").read()
    i = s.index("const DATA =")
    j = s.index("const LETTERS", i)
    blob = s[i:j].strip()[len("const DATA ="):].rstrip().rstrip(";")
    return json.loads(blob)


def kind_of(q):
    qid = str(q.get("qid", ""))
    if qid.startswith("pred-"):
        return "pred"
    if qid.startswith("tchr-"):
        return "teacher"
    return "real"


def eff_type(q):
    """与刷题页一致的题型：ty 字段优先，真题（ty 缺失）按选项数推断。"""
    ty = q.get("ty")
    if ty:
        return ty
    o = q.get("o") or []
    return "tf" if len(o) == 2 else "single"


def main():
    data = load_data()
    subjects = data["subjects"]
    out_subjects = []
    counts = {"total": 0}
    for sub in subjects:
        items = sub["items"]
        kinds = Counter(kind_of(q) for q in items)
        types = Counter(eff_type(q) for q in items)
        c = {
            "total": len(items),
            "real": kinds.get("real", 0),
            "teacher": kinds.get("teacher", 0),
            "pred": kinds.get("pred", 0),
            "answered": sub.get("answered"),
            "refCount": sub.get("refCount"),
            "by_type": dict(sorted(types.items())),
        }
        counts[sub["key"]] = c
        counts["total"] += len(items)
        out_subjects.append({
            "key": sub["key"],
            "label": sub.get("label"),
            "desc": sub.get("desc"),
            "count": len(items),
            "kinds": {k: v for k, v in kinds.items()},
            "items": items,
        })

    out = {
        "description": (
            "Current practice-bank snapshot: the exact question data loaded by "
            "question-bank/刷题.html (past-paper questions + teacher questions; "
            "AI prediction questions removed). Written by scripts/export_current_bank.py."
        ),
        "status": "current",
        "snapshot_date": datetime.now().strftime("%Y-%m-%d"),
        "source": "question-bank/刷题.html (const DATA)",
        "regenerate_with": "python3 scripts/export_current_bank.py",
        "scope": (
            "真题 105 + 教师题 324 = 429 题（Java 255 / Web 174）；"
            "被剔除的 487 道 AI 预测题见 removed-predicted-questions.json"
        ),
        "counts": counts,
        "subjects": out_subjects,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")

    print("written:", OUT, os.path.getsize(OUT), "bytes")
    for k, v in counts.items():
        if k != "total":
            print(" ", k, v)
    print("  total", counts["total"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
