#!/usr/bin/env python3
"""修正 predicted-questions.json 中两道 match（配对）题的答案错位（可重跑，幂等）。

发现来源：题库错题审计（match 题 L→R 映射展开核对）。

1. Java「Match each exception-handling keyword with its role.」
   L=[try, catch, finally, throw]
   R=[Always executes regardless of exception, Handles a thrown exception, Creates and throws an exception, Block of code that may throw]
   旧 a=[A,B,D,C] → try 被配到 "Always executes..."（应为 finally）、finally 被配到 "Creates and throws..."（应为 throw）
   正确 a=[D,B,A,C]（try→Block of code that may throw、catch→B、finally→A、throw→C）

2. Web「Match each HTML document tag with its role.」
   L=[<head>, <body>, <title>, <meta>]
   R=[Visible page content, Page title in browser tab, Metadata such as charset, Container for head elements]
   旧 a=[A,B,D,C] → head 被配到 "Visible page content"（应为 body）等
   正确 a=[D,A,B,C]（head→Container for head elements、body→Visible page content、title→Page title in browser tab、meta→Metadata such as charset）
"""
import json
import os

BASE = "/Users/delinger/Desktop/2026 考试/niit/question-bank"
PRED = os.path.join(BASE, "predicted-questions.json")

FIXES = [
    # (subject key, 题干精确前缀, 新 a, fixwhy)
    ("Java", "Match each exception-handling keyword with its role.",
     ["D", "B", "A", "C"],
     "原答案数组错位：try→A(Always executes)、finally→C(Creates and throws) 均与题意不符。"
     "更正为 try→D(Block of code that may throw)、catch→B、finally→A、throw→C。"),
    ("Web", "Match each HTML document tag with its role.",
     ["D", "A", "B", "C"],
     "原答案数组错位：<head>→A(Visible page content)、<body>→B(Page title) 均与题意不符。"
     "更正为 <head>→D(Container for head elements)、<body>→A(Visible page content)、"
     "<title>→B(Page title in browser tab)、<meta>→C(Metadata such as charset)。"),
]


def main():
    with open(PRED, encoding="utf-8") as f:
        data = json.load(f)
    hit = 0
    for subj, t, new_a, why in FIXES:
        s = [x for x in data["subjects"] if x["key"] == subj][0]
        for q in s["questions"]:
            if q.get("ty") == "match" and q.get("t") == t:
                q["a"] = new_a
                q["fixed"] = 1
                q["fixwhy"] = why
                hit += 1
    if hit != len(FIXES):
        raise SystemExit(f"命中 {hit} 题，预期 {len(FIXES)} 题 → 题干不匹配")
    with open(PRED, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"已修正 {hit} 道 match 题的答案")


if __name__ == "__main__":
    main()
