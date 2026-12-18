#!/usr/bin/env python3
"""解析 java/Java MCQs Review Questions.pdf -> /tmp/java_mcq_clean.json。"""
import json
import re
import sys

import pymupdf

PDF = sys.argv[1] if len(sys.argv) > 1 else "/Users/delinger/Desktop/2026 考试/niit/java/Java MCQs Review Questions.pdf"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/java_mcq_clean.json"
TITLE = "Object Oriented Programming in Java Review Questions"

doc = pymupdf.open(PDF)
rows = []
for pno, pg in enumerate(doc):
    ls = []
    for b in pg.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            t = "".join(s["text"] for s in l["spans"]).strip()
            if t:
                ls.append((round(l["bbox"][1], 1), round(l["bbox"][0], 1), t))
    ls.sort()
    for y, x, t in ls:
        if rows and rows[-1]["page"] == pno and abs(rows[-1]["y"] - y) < 5.0:
            rows[-1]["cells"].append((x, t))
        else:
            rows.append({"page": pno, "y": y, "cells": [(x, t)]})
    for r in rows:
        if r["page"] == pno:
            r["cells"].sort()

NUM = re.compile(r"^([1-4])\.\s*(.*)$")
SPLIT = re.compile(r"(?=(?<![A-Za-z0-9])[1-4]\.\s)")

qs = []
q = None
last_page, last_y = -1, -999


def flush():
    global q
    if q:
        qs.append(q)
        q = None


def col_of(x):
    """把 x 归到最近的选项列（0..3）"""
    cols = [53.8, 179.7, 305.6, 431.3]
    return min(range(4), key=lambda i: abs(cols[i] - x))


for r in rows:
    pno, y = r["page"], r["y"]
    newpage = pno != last_page
    gap = 999 if newpage else y - last_y

    row_has_opt = any(NUM.match(t) for _, t in r["cells"])
    if not row_has_opt:
        # 非选项行
        for x, t in r["cells"]:
            if t.startswith(TITLE):
                continue
            if q is None or (len(q["opts"]) >= 4 and gap > 18):
                flush()
                q = {"stem": [t], "opts": {}, "optcol": {}, "page": pno}
            elif not q["opts"]:
                q["stem"].append(t)
            else:
                # 选项续行：贴到最近的列
                c = col_of(x)
                k = None
                for kk, cc in q["optcol"].items():
                    if cc == c:
                        k = kk
                if k is None:
                    k = sorted(q["opts"])[-1]
                q["opts"][k] += " " + t
        last_page, last_y = pno, y
        continue

    # 选项行
    for x, t in r["cells"]:
        if t.startswith(TITLE):
            continue
        parts = SPLIT.split(t) if NUM.match(t) else [t]
        for part in parts:
            part = part.strip()
            if not part:
                continue
            m = NUM.match(part)
            if m:
                k, val = m.group(1), m.group(2).strip()
                if q is None or (len(q["opts"]) >= 4 and gap > 18 and len(val) > 20):
                    # 带编号的长题干
                    flush()
                    q = {"stem": [val], "opts": {}, "optcol": {}, "page": pno}
                else:
                    if q is None:
                        q = {"stem": [], "opts": {}, "optcol": {}, "page": pno}
                    q["opts"][k] = val
                    q["optcol"][k] = col_of(x)
            else:
                # 纯文本 cell：续行或题干
                if q is None or not q["opts"]:
                    if q is None:
                        q = {"stem": [part], "opts": {}, "optcol": {}, "page": pno}
                    else:
                        q["stem"].append(part)
                else:
                    c = col_of(x)
                    k = None
                    for kk, cc in q["optcol"].items():
                        if cc == c:
                            k = kk
                    if k is None:
                        k = sorted(q["opts"])[-1]
                    q["opts"][k] += " " + part
    last_page, last_y = pno, y

flush()

out = []
for q in qs:
    stem = " ".join(s for s in q["stem"] if s).strip()
    stem = re.sub(r"^\d+\.\s*", "", stem).replace("\u037e", ";")
    opts = {k: re.sub(r"\s+", " ", v).strip().replace("\u037e", ";") for k, v in sorted(q["opts"].items())}
    out.append({"stem": stem, "opts": opts, "page": q["page"]})

# ---- 后处理：修复 PDF 排版造成的列归属错误（已人工核对坐标）
for q in out:
    if q["stem"].startswith("A developer needs to store a formatted JSON message"):
        q["opts"] = {"1": "char", "2": "Text block", "3": "boolean", "4": "StringBuffer capacity"}
    if q["stem"].startswith("Which constructor receives values during object creation?"):
        q["opts"] = {"1": "Default constructor", "2": "Parameterized constructor",
                     "3": "Private field", "4": "Static import"}
    if q["stem"].startswith("Which statement about an abstract class is correct?"):
        q["opts"] = {"1": "It can be instantiated directly", "2": "It cannot contain fields",
                     "3": "It can define common behavior and abstract methods", "4": "It must always be final"}

json.dump(out, open(OUT, "w"), ensure_ascii=False, indent=1)
bad = [i for i, q in enumerate(out) if len(q["opts"]) != 4 or not q["stem"] or any(not v for v in q["opts"].values())]
print(f"q={len(out)} bad={len(bad)} {bad[:30]}")
