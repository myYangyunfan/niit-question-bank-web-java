#!/usr/bin/env python3
"""修正 Web 教师题库 Q032「Which property is used to change the background color?」的答案。

背景：Web 复习 PDF 把这道题标为 D（all of the above），但 CSS 规范里设置背景色的属性是
**background-color**（B）；bgcolor 是 HTML 属性，background 是简写属性。教师题库 Q032
本身给的是 B，保持 B 但对齐来源说法并加更正说明（fixwhy）。

可重复运行（幂等）。
"""
import json
import os

BASE = "/Users/delinger/Desktop/2026 考试/niit/question-bank"
TEACHER = os.path.join(BASE, "teacher-questions.json")

T = "Which property is used to change the background color?"
WHY = ("Web 复习 PDF 把这道题标成 D（all of the above），与 CSS 规范不符：设置背景色的属性是 "
       "background-color（B）；bgcolor 是 HTML 属性，background 是设置全部背景属性的简写。"
       "教师题库 Q032 给的答案 B 正确，以 B 为准。")


def main():
    data = json.load(open(TEACHER, encoding="utf-8"))
    web = [s for s in data["subjects"] if s["key"] == "Web"][0]
    hit = 0
    for q in web["questions"]:
        if q["t"].strip().lower() == T.lower():
            q["a"] = ["B"]
            q["fixed"] = 1
            q["fixwhy"] = WHY
            hit += 1
    if not hit:
        raise SystemExit("未找到该题")
    json.dump(data, open(TEACHER, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps({"fixed": hit}, ensure_ascii=False))


if __name__ == "__main__":
    main()
