#!/usr/bin/env python3
"""把 Web Front End Review Material(2).pdf（带官方答案版）中漏掉的题并入 teacher-questions.json（Web 教师题库）。

来源文件（web/ 下）：
  - Web_Front_End_Review_Material(2).pdf  —— 第 2 版，带 50 MCQ / 20 判断 / 20 填空 / 19 简答答案
  经比对，现有 694 题库已覆盖全部 50 MCQ、19 简答、16 判断、3 填空。
  本脚本补入剩余 4 判断 + 17 填空（共 21 题）。

可重复运行：按归一化题干去重。
"""
import html
import json
import os
import re

BASE = "/Users/delinger/Desktop/2026 考试/niit/question-bank"
TEACHER = os.path.join(BASE, "teacher-questions.json")
PRED = os.path.join(BASE, "predicted-questions.json")
RAW = os.path.join(BASE, "raw-questions-2026-12-16.json")

WHY_TF = "Web 复习 PDF 原题（带官方答案）"
WHY_BL = "Web 复习 PDF 原题（带官方答案）"

# (ty, 题干, 选项, 答案, nb)  —— 答案 A=True / B=False
Q = [
    ("tf", "HTML stands for HyperText Markup Language.", ["True", "False"], ["A"], 0),
    ("tf", "The action attribute of a <form> specifies where the form data is sent.", ["True", "False"], ["A"], 0),
    ("tf", "In CSS, the padding property controls the space between the content and the border.", ["True", "False"], ["A"], 0),
    ("tf", "jQuery is a JavaScript library that simplifies HTML document traversal and manipulation.", ["True", "False"], ["A"], 0),
    ("blank", "The <________> element is used to insert a line break in an HTML document.", [], ["<br>", "br"], 0),
    ("blank", "The ________ attribute of the <td> tag is used to make a cell span across multiple columns.", [], ["colspan"], 0),
    ("blank", "The <________> element is used to group related form elements together with a visible border and a caption.", [], ["<fieldset>", "fieldset"], 0),
    ("blank", "In CSS, the ________ property controls the space between the content of an element and its border.", [], ["padding"], 0),
    ("blank", "The <________> tag is used to create a hyperlink that links one webpage to another.", [], ["<a>", "a"], 0),
    ("blank", "The <________> tag is used to define a table data/cell in a table row.", [], ["<td>", "td"], 0),
    ("blank", "HTML stands for ________ ________ ________ ________.", [], ["HyperText Markup Language"], 0),
    ("blank", "The <________> tag is used to define a table row.", [], ["<tr>", "tr"], 0),
    ("blank", "The ________ attribute merges two or more rows in a table cell.", [], ["rowspan"], 0),
    ("blank", "The <________> tag is used to create a dropdown list in a form.", [], ["<select>", "select"], 0),
    ("blank", "The ________ attribute of a form specifies where the form data is sent.", [], ["action"], 0),
    ("blank", "In JavaScript, the keyword ________ is used to declare a constant variable.", [], ["const"], 0),
    ("blank", "The method ________ writes a message to the browser console.", [], ["console.log()", "console.log"], 0),
    ("blank", "The strict equality operator in JavaScript is ________.", [], ["==="], 0),
    ("blank", "The ________ symbol is used as the alias for jQuery.", [], ["$"], 0),
    ("blank", "The jQuery method ________ is used to hide the selected elements.", [], ["hide()", "hide"], 0),
    ("blank", "In CSS, the ________ selector is used to target an element by its ID.", [], ["#", "# (hash / id selector)", "id selector"], 0),
]


def norm(t):
    t = html.unescape(t or "")
    return re.sub(r"\s+", " ", t).strip().lower()


def core(t):
    t = norm(t).replace("_", " ")
    return re.sub(r"[^a-z0-9 ]", "", t).strip()


def existing_stems():
    stems = []
    raw = json.load(open(RAW, encoding="utf-8"))
    for qs in raw.values():
        for q in qs:
            if q.get("title"):
                stems.append((norm(q["title"]), core(q["title"])))
    for fn in (PRED, TEACHER):
        data = json.load(open(fn, encoding="utf-8"))
        for s in data["subjects"]:
            for q in s["questions"]:
                stems.append((norm(q["t"]), core(q["t"])))
    return stems


def main():
    data = json.load(open(TEACHER, encoding="utf-8"))
    web = [s for s in data["subjects"] if s["key"] == "Web"][0]
    ex = existing_stems()
    exact = {n for n, _ in ex}
    cores = [c for _, c in ex if len(c) >= 40]
    added, skipped = 0, []
    n_tf = n_bl = 0
    for ty, t, o, a, nb in Q:
        n, c = norm(t), core(t)
        dup = n in exact or (ty == "tf" and len(c) >= 40 and any(c in x for x in cores))
        if dup:
            skipped.append(t)
            continue
        item = {"ty": ty, "t": t, "o": list(o), "a": list(a), "src": "", "why": WHY_TF if ty == "tf" else WHY_BL}
        if ty == "blank":
            n_bl += 1
            item["src"] = "Web 复习 PDF · 填空 #%02d" % n_bl
        else:
            n_tf += 1
            item["src"] = "Web 复习 PDF · 判断 #%02d" % n_tf
        web["questions"].append(item)
        added += 1
        exact.add(n)
    with open(TEACHER, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(json.dumps({"added": added, "skipped": len(skipped), "added_tf": n_tf,
                      "added_blank": n_bl, "web_teacher_total": len(web["questions"])},
                     ensure_ascii=False, indent=2))
    for t in skipped:
        print("SKIP(dup):", t[:100])


if __name__ == "__main__":
    main()
