#!/usr/bin/env python3
"""把 predicted-questions.json + teacher-questions.json 合并进题库 MD/JSON。可重复运行（幂等）。"""
import json, os

BASE = "/Users/delinger/Desktop/2026 考试/niit/question-bank"
L = "ABCDEF"

# 源文件 → 标记字段 → 中文标签
SOURCES = [
    ("predicted-questions.json", "predicted", "预测题"),
    ("teacher-questions.json", "from_teacher", "教师题"),
]
FLAGS = [flag for _, flag, _ in SOURCES]
TYPE_CN = {"single": "单选", "multi": "多选", "tf": "判断", "blank": "填空", "essay": "简答", "match": "配对"}
SUB_CN = {"descriptive": "描述题", "essay": "论述题", "long": "长答题"}


def load_groups():
    """返回 {subject_key: [(flag, label, questions), ...]}"""
    out = {}
    for fn, flag, label in SOURCES:
        path = os.path.join(BASE, fn)
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        for s in data["subjects"]:
            out.setdefault(s["key"], []).append((flag, label, s["questions"]))
    return out


def q_to_bank(q, idx, flag):
    opts = {}
    for i, o in enumerate(q.get("o", [])):
        opts[L[i]] = o
    item = {
        "index": idx,
        "title": q["t"],
        "options": opts,
        "answer": q["a"],
        "userAnswers": {},
        "examIds": [],
        "questionIds": [],
        "type": q["ty"],
        "source": q.get("src", ""),
        "reason": q.get("why", ""),
    }
    if q.get("L"): item["left"] = q["L"]
    if q.get("R"): item["right"] = q["R"]
    if q.get("sub"): item["sub"] = q["sub"]
    if q.get("nb"): item["nb"] = q["nb"]
    if q.get("fixwhy"):
        item["fixwhy"] = q["fixwhy"]
        if q.get("fixed"): item["fixed"] = 1
    if not q["a"] and q.get("refAnswers"):
        item["refAnswer"] = q["refAnswers"]
        item["refWhy"] = q.get("refWhy", "")
    item[flag] = True
    return item


def answer_line(q):
    ty = q["ty"]
    if not q["a"] and q.get("refAnswers"):
        det = []
        for a in q["refAnswers"]:
            i = L.index(a) if a in L else -1
            if i >= 0 and i < len(q.get("o", [])):
                det.append(q["o"][i])
        return ("**参考答案（官方未公布）**：`" + "、".join(q["refAnswers"]) + "`"
                + ("（" + " / ".join(det) + "）" if det else "") + "\n**理由**：" + q.get("refWhy", ""))
    if ty == "blank":
        return "**正确答案**：" + " / ".join(q["a"])
    if ty == "multi":
        return "**正确答案**：" + "、".join(q["a"]) + "（多选）"
    if ty == "essay":
        return "**参考答案**：\n\n```\n" + "\n".join(q["a"]) + "\n```"
    if ty == "match":
        LET = "ABCDEFGH"
        pairs = []
        for i, x in enumerate(q["a"]):
            ri = LET.index(x) if x in LET else -1
            right = q["R"][ri] if 0 <= ri < len(q.get("R", [])) else "?"
            pairs.append(f"{i+1}. {q['L'][i]} → {x}. {right}")
        return "**正确配对**：\n\n" + "\n".join(pairs) + "\n\n**右列选项**：" + "；".join(f"{LET[i]}. {v}" for i, v in enumerate(q.get("R", [])))
    det = []
    for a in q["a"]:
        i = L.index(a) if a in L else -1
        if i >= 0 and i < len(q.get("o", [])):
            det.append(q["o"][i])
    return "**正确答案**：`" + "、".join(q["a"]) + "` （" + " / ".join(det) + "）"


def merge_json(subject_key, groups):
    path = os.path.join(BASE, f"{subject_key.lower()}-question-bank.json")
    with open(path, encoding="utf-8") as f:
        bank = json.load(f)
    # 幂等：移除旧的补充题（预测 + 教师）
    bank["questions"] = [q for q in bank["questions"] if not any(q.get(fl) for fl in FLAGS)]
    start = len(bank["questions"])
    idx = start
    for flag, _, qs in groups:
        for q in qs:
            idx += 1
            bank["questions"].append(q_to_bank(q, idx, flag))
    bank["count"] = len(bank["questions"])
    with open(path, "w", encoding="utf-8") as f:
        json.dump(bank, f, ensure_ascii=False, indent=2)
    return bank["count"], start


def merge_md(subject_key, groups, start_n):
    path = os.path.join(BASE, f"{subject_key.lower()}-question-bank.md")
    with open(path, encoding="utf-8") as f:
        md = f.read()
    # 幂等：截断旧的补充题段落
    for label in ["预测题", "教师题"]:
        marker = f"\n---\n\n# 补充{label}"
        if marker in md:
            md = md.split(marker)[0]
    cursor = start_n
    for flag, label, qs in groups:
        marker = f"\n---\n\n# 补充{label}"
        lines = [marker]
        lines.append(f"\n> 以下 {len(qs)} 题为{label}（多题型），非平台真题，供冲刺练习。\n")
        for q in qs:
            cursor += 1
            tcn = TYPE_CN[q['ty']]
            if q.get("sub") in SUB_CN:
                tcn = SUB_CN[q["sub"]]
            lines.append(f"\n## {cursor}. [{tcn}] {q['t']}\n")
            if q['ty'] == "match":
                lines.append("**左列**：" + "；".join(f"{i+1}. {v}" for i, v in enumerate(q.get("L", []))))
                lines.append("**右列**：" + "；".join(f"{L[i]}. {v}" for i, v in enumerate(q.get("R", []))))
            for i, o in enumerate(q.get("o", [])):
                lines.append(f"- **{L[i]}.** {o}")
            lines.append("")
            lines.append(answer_line(q))
            lines.append(f"**来源**：{q.get('src','')}")
            if q.get("why"):
                lines.append(f"**说明**：{q.get('why','')}")
            if q.get("fixwhy"):
                lines.append(f"**更正说明**：{q.get('fixwhy')}")
            lines.append("\n---")
        md = md + "\n".join(lines) + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(md)


def main():
    groups = load_groups()
    summary = {}
    for key, gs in groups.items():
        cnt, start = merge_json(key, gs)
        merge_md(key, gs, start)
        detail = {}
        for flag, label, qs in gs:
            types = {}
            for q in qs:
                types[q["ty"]] = types.get(q["ty"], 0) + 1
            detail[label] = {"count": len(qs), "types": types}
        summary[key] = {"total": cnt, "detail": detail}
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
