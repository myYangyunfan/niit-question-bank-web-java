#!/usr/bin/env python3
"""Rebuild NIIT Java/Web question banks + practice HTML from raw paper export (2026-12-16)."""
import html
import json
import os
import re
import sys
from collections import OrderedDict

BASE = "/Users/delinger/Desktop/2026 考试/niit/question-bank"
# 2026-12-26 起：刷题本默认只保留「老师给的题」（真题 + 教师题），AI 生成的预测题（pred-*）不入页。
# 需要恢复全部 916 题时传 --with-predicted；被剔除的预测题完整存档在 removed-predicted-questions.json。
INCLUDE_PREDICTED = "--with-predicted" in sys.argv
RAW = os.path.join(BASE, "raw-questions-2026-12-16.json")
TEMPLATE_HTML = os.path.join(BASE, "刷题.base.html")
PREDICTED = os.path.join(BASE, "predicted-questions.json")
TEACHER = os.path.join(BASE, "teacher-questions.json")

EXAMS = {
    4643: {"name": "SHZU-JAVA-MCPT-SEP26-B1B2", "date": "2026-09-29", "subject": "Java", "score": "20 / 20", "publish": True},
    4676: {"name": "MCPT-Java-Sep26-B2", "date": "2026-10-14", "subject": "Java", "score": "未考试", "publish": False},
    4705: {"name": "SHZU-JAVA-MCPT-OCT26-B1B2", "date": "2026-11-06", "subject": "Java", "score": "未公布", "publish": False},
    4803: {"name": "SHZU-JAVA-MCPT-NOV26-B1B2", "date": "2026-12-04", "subject": "Java", "score": "未公布", "publish": False},
    4668: {"name": "Grade 25 WEB Sep 2026 B1 B2", "date": "2026-10-09", "subject": "Web", "score": "18 / 20", "publish": True},
    4724: {"name": "G25-Web-Oct-B1B2-ClassTest", "date": "2026-11-06", "subject": "Web", "score": "18 / 20", "publish": True},
    4834: {"name": "Web-SEP-MonthlyExam-B2-R5J1300163 Keeran", "date": "2026-12-07", "subject": "Web", "score": "未考试", "publish": True},
}

SUBJECT_META = {
    "Java": {"label": "Java", "desc": "NIIT · 2026 年 9 月起"},
    "Web": {"label": "Web 前端", "desc": "HTML / CSS 基础"},
}

LETTERS = "ABCDEF"


def norm(t):
    t = (t or "").strip()
    for _ in range(2):
        t = html.unescape(t)
    t = re.sub(r"<br\s*/?>", " ", t, flags=re.I)
    return re.sub(r"\s+", " ", t).strip()


def load_raw():
    with open(RAW, encoding="utf-8") as f:
        return json.load(f)


def merge_group(records):
    """records: list of (exam_id, q). Pick a base record, keep its option order & answers."""
    def rank(r):
        eid, q = r
        has_a = bool(q.get("answers"))
        has_u = bool(q.get("userAnswers"))
        return (1 if (has_a and has_u) else 0, 1 if has_a else 0, 1 if has_u else 0)

    ordered = sorted(records, key=rank, reverse=True)
    base_eid, base = ordered[0]
    opts = [norm(o) for o in (base.get("options") or [])]
    ans = [a.strip().upper() for a in (base.get("answers") or []) if a and a.strip()]
    # 人工更正的答案（fix_answer_overrides.py 写入 answerOverride/answerWhy）：优先级最高
    override = None
    for _eid, _q in records:
        if _q.get("answerOverride"):
            override = ([x.strip().upper() for x in _q["answerOverride"] if x and x.strip()],
                        (_q.get("answerWhy") or "").strip())
            break
    if override:
        ans = override[0]
    mine = {eid: [x.strip().upper() for x in (q.get("userAnswers") or []) if x and x.strip()]
            for eid, q in records if q.get("userAnswers")}
    ex_ids = []
    for eid, _ in records:
        if eid not in ex_ids:
            ex_ids.append(eid)
    qids = [q.get("questionId") for _, q in records]
    # 官方未公布答案时，取人工智能核对过的参考答案（add_ref_answers.py 写入）
    ref_ans, ref_why = [], ""
    if not ans:
        for _eid, _q in records:
            if _q.get("refAnswers"):
                ref_ans = [x.strip().upper() for x in _q["refAnswers"] if x and x.strip()]
                ref_why = (_q.get("refWhy") or "").strip()
                break
    return {
        "title": norm(base.get("title")),
        "options": opts,
        "answers": ans,
        "refAnswers": ref_ans,
        "refWhy": ref_why,
        "answerOverride": override[0] if override else [],
        "answerWhy": override[1] if override else "",
        "userAnswers": mine,
        "examIds": ex_ids,
        "questionIds": qids,
        "qid": qids[0],
        "base_exam": base_eid,
    }


def build_subject(subject, raw, exam_ids):
    grouped = OrderedDict()
    for eid in exam_ids:
        for q in raw[str(eid)]:
            key = norm(q.get("title"))
            if not key:
                continue
            grouped.setdefault(key, []).append((eid, q))
    items = [merge_group(v) for v in grouped.values()]
    return items


def markdown(subject, items, exam_ids):
    L = []
    L.append(f"# {subject} 题库（NIIT · 2026 年 9 月起）\n")
    L.append("## 数据来源\n")
    L.append("| 考试名称 | 考试日期 | 我的成绩 | 官方答案 |")
    L.append("| :--- | :--- | :--- | :--- |")
    for eid in exam_ids:
        m = EXAMS[eid]
        L.append(f"| {m['name']} | {m['date']} | {m['score']} | {'已公布' if m['publish'] else '未公布'} |")
    L.append("")
    known = sum(1 for i in items if i["answers"])
    refn = sum(1 for i in items if not i["answers"] and i.get("refAnswers"))
    L.append(f"共 **{len(items)}** 道题（已跨场次去重），其中 **{known}** 道有官方答案" + (f"、**{refn}** 道为参考答案（官方未公布，已核对）" if refn else "") + "。\n")
    L.append("> 说明：`answers` 为官方标准答案，`refAnswers` 为官方未公布时补的参考答案（非官方，附理由）；`我的作答` 仅在本人参加过该场考试时有值（选项顺序各场可能不同，字母以本卷展示的选项顺序为准）。\n")
    L.append("---\n")
    for idx, it in enumerate(items, 1):
        L.append(f"## {idx}. {it['title']}\n")
        for i, o in enumerate(it["options"]):
            L.append(f"- **{LETTERS[i]}.** {o}")
        L.append("")
        if it["answers"]:
            detail = []
            for a in it["answers"]:
                if a and a[0] in LETTERS:
                    pos = LETTERS.index(a[0])
                    if pos < len(it["options"]):
                        detail.append(it["options"][pos])
            L.append(f"**正确答案**：`{'、'.join(it['answers'])}`" + (f"（{'; '.join(detail)}）" if detail else ""))
            if it.get("answerWhy"):
                L.append(f"**更正说明**：{it['answerWhy']}")
        elif it.get("refAnswers"):
            detail = []
            for a in it["refAnswers"]:
                if a and a[0] in LETTERS:
                    pos = LETTERS.index(a[0])
                    if pos < len(it["options"]):
                        detail.append(it["options"][pos])
            L.append(f"**参考答案（官方未公布）**：`{'、'.join(it['refAnswers'])}`" + (f"（{'; '.join(detail)}）" if detail else ""))
            if it.get("refWhy"):
                L.append(f"**理由**：{it['refWhy']}")
        else:
            L.append("**正确答案**：*该场考试未公布成绩，暂无官方答案*")
        mine_parts = []
        for eid, ua in it["userAnswers"].items():
            if not ua:
                continue
            mark = ""
            if it["answers"]:
                # compare by option text if exam options differ; own letters are consistent with own paper
                pass
            mine_parts.append(f"{EXAMS[eid]['name']}：`{'、'.join(ua)}`")
        if mine_parts:
            L.append("**我的作答**：" + "；".join(mine_parts))
        L.append("**来源**：" + "；".join(f"{EXAMS[e]['name']}（{EXAMS[e]['date']}）" for e in it["examIds"]))
        L.append(f"**题目 ID**：{', '.join(str(q) for q in it['questionIds'])}")
        L.append("\n---\n")
    return "\n".join(L)


def main():
    raw = load_raw()
    out = {}
    for subject in ("Java", "Web"):
        exam_ids = [e for e, m in EXAMS.items() if m["subject"] == subject]
        exam_ids.sort(key=lambda e: EXAMS[e]["date"])
        items = build_subject(subject, raw, exam_ids)

        md = markdown(subject, items, exam_ids)
        with open(os.path.join(BASE, f"{subject.lower()}-question-bank.md"), "w", encoding="utf-8") as f:
            f.write(md)

        bank = {
            "subject": subject,
            "exams": [{"examId": e, **EXAMS[e]} for e in exam_ids],
            "count": len(items),
            "questions": [
                {
                    "index": i + 1,
                    "title": it["title"],
                    "options": {LETTERS[k]: o for k, o in enumerate(it["options"])},
                    "answer": it["answers"],
                    "refAnswer": it.get("refAnswers") or [],
                    "refWhy": it.get("refWhy") or "",
                    "answerSource": "official" if it["answers"] else ("reference" if it.get("refAnswers") else "none"),
                    "answerOverride": it.get("answerOverride") or [],
                    "answerWhy": it.get("answerWhy") or "",
                    "userAnswers": {str(k): v for k, v in it["userAnswers"].items() if v},
                    "examIds": it["examIds"],
                    "questionIds": it["questionIds"],
                }
                for i, it in enumerate(items)
            ],
        }
        with open(os.path.join(BASE, f"{subject.lower()}-question-bank.json"), "w", encoding="utf-8") as f:
            json.dump(bank, f, ensure_ascii=False, indent=2)

        out[subject] = {"exams": len(exam_ids), "unique": len(items),
                        "answered": sum(1 for i in items if i["answers"]),
                        "ref": sum(1 for i in items if not i["answers"] and i.get("refAnswers")),
                        "items": items}

    # ---- HTML data ----
    subjects = []
    for subject in ("Java", "Web"):
        meta = SUBJECT_META[subject]
        items = out[subject]["items"]
        arr = []
        for i, it in enumerate(items, 1):
            ref = (not it["answers"]) and bool(it.get("refAnswers"))
            item = {
                "id": i,
                "t": it["title"],
                "o": it["options"],
                "a": it["answers"] or (it.get("refAnswers") or []),
                "mine": {str(k): v for k, v in it["userAnswers"].items() if v},
                "src": [EXAMS[e]["name"] for e in it["examIds"]],
                "qid": it["qid"],
            }
            if ref:
                item["ref"] = 1
                if it.get("refWhy"):
                    item["refwhy"] = it["refWhy"]
            if it.get("answerOverride"):
                item["fixed"] = 1
                if it.get("answerWhy"):
                    item["fixwhy"] = it["answerWhy"]
            arr.append(item)
        # ---- 合并预测题 + 教师题（多题型）----
        def merge_extra(path, prefix, default_src):
            extra = []
            if not os.path.exists(path):
                return extra
            with open(path, encoding="utf-8") as pf:
                data = json.load(pf)
            for ps in data["subjects"]:
                if ps["key"] != subject:
                    continue
                for j, q in enumerate(ps["questions"]):
                    extra.append({
                        "id": 0,  # 后面统一重排
                        "t": q["t"],
                        "o": q.get("o", []),
                        "a": q["a"],
                        "mine": {},
                        "src": [q.get("src", default_src) + (" · " + q.get("why", "") if q.get("why") else "")],
                        "qid": "%s-%s-%03d" % (prefix, subject.lower(), j + 1),
                        "ty": q["ty"],   # single | multi | tf | blank | essay | match
                    })
                    if q.get("L"): extra[-1]["L"] = q["L"]   # 配对题左列
                    if q.get("R"): extra[-1]["R"] = q["R"]   # 配对题右列
                    if q.get("sub"): extra[-1]["sub"] = q["sub"]  # descriptive/essay/long
                    if q.get("nb"): extra[-1]["nb"] = q["nb"]    # 填空题空位数量（>1 为多空题）
                    if q.get("fixwhy"):                         # 人工答案更正说明（fix_*_q.py 写入）
                        extra[-1]["fixwhy"] = q["fixwhy"]
                        if q.get("fixed"): extra[-1]["fixed"] = 1
                    if not extra[-1]["a"] and q.get("refAnswers"):
                        extra[-1]["a"] = q["refAnswers"]
                        extra[-1]["ref"] = 1
                        if q.get("refWhy"):
                            extra[-1]["refwhy"] = q["refWhy"]
            return extra

        if INCLUDE_PREDICTED:
            arr.extend(merge_extra(PREDICTED, "pred", "预测题"))
        arr.extend(merge_extra(TEACHER, "tchr", "教师题"))
        for idx, x in enumerate(arr, 1):   # 重排连续 id
            x["id"] = idx
        subjects.append({
            "key": subject,
            "label": meta["label"],
            "desc": meta["desc"],
            "count": len(arr),
            "answered": sum(1 for x in arr if x["a"] and not x.get("ref")),
            "refCount": sum(1 for x in arr if x.get("ref")),
            "items": arr,
        })

    with open(TEMPLATE_HTML, encoding="utf-8") as f:
        h = f.read()
    payload = json.dumps({"subjects": subjects}, ensure_ascii=False)
    # 防止参考答案中的 </script> 提前闭合 HTML script 标签（JSON 中 <\/script> 解析后仍为 </script>）
    payload = payload.replace("</script", "<\\/script")
    h2 = re.sub(r"const DATA = \{.*?\};\nconst LETTERS", lambda m: "const DATA = " + payload + ";\nconst LETTERS", h, count=1, flags=re.S)
    assert "const DATA = " + payload[:40] in h2, "DATA 注入失败：模板中未找到 const DATA 块"
    if h2 == h:
        print("刷题.html 已是最新，跳过重写")
    with open(os.path.join(BASE, "刷题.html"), "w", encoding="utf-8") as f:
        f.write(h2)

    print(json.dumps({k: {"exams": v["exams"], "unique": v["unique"], "answered": v["answered"]} for k, v in out.items()}, ensure_ascii=False, indent=2))
    print("html bytes:", len(h2))


if __name__ == "__main__":
    main()
