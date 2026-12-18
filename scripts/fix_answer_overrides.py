#!/usr/bin/env python3
"""官方答案技术性错误的人工更正（可重跑，幂等）。

用法：在 raw 数据里给题目加 `answerOverride` 字段（[字母] + 理由），
build_bank_v2.merge_group 会优先使用它，确保用 `build_bank_v2.py` 重建时更正不丢。

当前覆盖：
- 59011（Web 36，G25-Web-Oct-B1B2-ClassTest）rowspan 合并 4 行为单格：
  官方返回 B（5）不符合 HTML 规范；rowspan 值 = 合并的**行数**，4 行应为 4 → A。
  交叉证据：教师题库 Q095（同一道题变体）标准答案为 4；收藏的 Ch3 PPT 示例
  rowspan=\"6\" 用于 1 标题行 + 5 数据行（= 总行数 6）。
"""
import json
import os

BASE = "/Users/delinger/Desktop/2026 考试/niit/question-bank"
RAW = os.path.join(BASE, "raw-questions-2026-12-16.json")

FIXES = {
    59011: {
        "answerOverride": ["A"],
        "answerWhy": "rowspan 的值 = 合并的行数（含自己），4 行合成一个单元格应为 rowspan=\"4\"。平台官方答案标记 B（5）与 HTML 规范不符（与教师题库 Q095 同题变体答案 4 一致，Ch3 PPT 示例也印证 total rows = rowspan 值）。",
    },
}


def main():
    with open(RAW, encoding="utf-8") as f:
        raw = json.load(f)
    touched = 0
    found = set()
    for eid, qs in raw.items():
        for q in qs:
            qid = q.get("questionId")
            if qid in FIXES:
                found.add(qid)
                q.update(FIXES[qid])
                touched += 1
    missing = set(FIXES) - found
    if missing:
        raise SystemExit(f"questionId 不在 raw 数据中: {sorted(missing)}")
    with open(RAW, "w", encoding="utf-8") as f:
        json.dump(raw, f, ensure_ascii=False, indent=1)
    print(f"已写入答案更正 {touched} 条记录（涉及 {len(found)} 道题的 questionId）")


if __name__ == "__main__":
    main()
