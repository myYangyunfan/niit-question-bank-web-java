# 期末仿真卷 · 题库原题版（Java 8 套 + Web 8 套）

纯英文仿真期末卷，LaTeX（pdflatex）排版，每套满分 100 分，卷末附独立答案册。
**本版已剔除全部自编补题**，每题都来自题库原题（真题 / 教师题 / 预测题），方便先把老师给的题刷完。
被剔除的自编题与题库覆盖情况都写成 JSON 留档（见第 5 节）。

> ⚠️ **与刷题本的口径差异（2026-12-26）**：刷题本 `question-bank/刷题.html` 已另行剔除 487 道 AI 预测题，
> 只留老师给的题（真题 105 + 教师题 324 = 429 题）；本目录 16 套卷仍按**完整题库快照**（真题 + 教师题 + 预测题，
> Java 460 / Web 456）组卷 —— 否则题库原题凑不出 8 套 × 100 分（预测题在卷面占 Java 190 / Web 266 道）。
> 被刷题本剔除的预测题存档在 `question-bank/removed-predicted-questions.json`，组卷脚本会从该 JSON 读回预测题、保持 16 套卷不变。

## 1. 成品位置

| 科目 | 正卷（tex） | 成品 PDF |
|---|---|---|
| Java Programming | `Java/Java-Mock-Paper-1..8.tex` | `pdf/Java-Mock-Paper-1..8.pdf`（9–10 页） |
| Web Technology | `Web/Web-Mock-Paper-1..8.tex` | `pdf/Web-Mock-Paper-1..8.pdf`（9–10 页） |

## 2. 每套结构（题库原题版，题库库存配平，总分 100）

**Java Programming**（52 题 / 100 分）

| 节 | 题型 | 题数 | 每题 | 小计 |
|---|---|---|---|---|
| 1 | Multiple Choice Questions | 28 | 1 | 28 |
| 2 | Fill in the Blanks | 10 | 2 | 20 |
| 3 | True or False | 10 | 1 | 10 |
| 4 | Match the Following | 2 | 2 | 4 |
| 5 | Descriptive Questions | 1 | 8 | 8 |
| 6 | Essay Questions | 3 | 10 | 30 |
| | **Total** | **52** | | **100** |

**Web Technology**（53 题 / 100 分）

| 节 | 题型 | 题数 | 每题 | 小计 |
|---|---|---|---|---|
| 1 | Multiple Choice Questions | 31 | 1 | 31 |
| 2 | Fill in the Blanks | 8 | 2 | 16 |
| 3 | True or False | 7 | 1 | 7 |
| 4 | Match the Following | 3 | 2 | 6 |
| 5 | Long Questions | 4 | 10 | 40 |
| | **Total** | **53** | | **100** |

> 为什么题量不是结构图上的 20/5/6/6/5/4？结构图的题量需要自编题补缺（题库原题只有：Java 配对 22、简答 12、论述 28；
> Web 配对 26、长答 38），要 8 套 × 原题量凑不出来。本版保持「六节 / 五节 + 题型顺序 + 总分 100 + 2 小时」不变，
> 只把各节题数按库存配平；结构说明用斜体印在每份卷首。
> 想要**完全对齐结构图的版本**（含自编补题，Java 46 题 / Web 41 题）：`python3 scripts/build_exam_papers.py --with-extra`
> 再 `python3 scripts/compile_exam_papers.py`（会覆盖当前 tex/pdf，用完记得重跑默认命令切回来）。

## 3. 题库覆盖（8 套合计）

| 科目 | 题库总题 | 已进卷 | 覆盖率 | 未进卷 | 卷面题源构成 |
|---|---|---|---|---|---|
| Java | 460 | 432 | 93.9% | 28 | 真题 57 · 教师 185 · 预测 190 |
| Web | 456 | 424 | 93.0% | 32 | 真题 42 · 教师 116 · 预测 266 |

- 跨卷零重复（qid 与题干双向校验），同卷避免近似题干。
- 这里的「题库总题」按**完整题库快照**（含预测题）计；刷题本当前只显示真题 + 教师题 429 题。
- 未进卷的 28 + 32 题（多是单选题、判断题的余量）逐题列在 `bank-coverage.json` 的 `unused` 里；其中预测题 qid 需先 `python3 scripts/build_bank_v2.py --with-predicted` 恢复刷题本，或直接查 `question-bank/removed-predicted-questions.json`。
- 判断题答案按题库库存倾斜（题库本身 Java 58T/28F、Web 41T/25F）：每卷 T 比 F 多 1–4 个，属有意为之（不然 F 题用不完）。

## 4. 仿真要素

- 卷首：SHIHEZI UNIVERSITY / School of Information Science and Technology • Software Engineering (NIIT)、
  科目与 Mock Paper N、2025–2026 学年第一学期、Time Allowed: 2 Hours、Total Marks: 100、
  Candidate Name / Student ID / Class 填空线。
- Instructions 6 条（含 "All answers must be written in English"）、分值表、Section 标题带题数 × 分值 × 小计。
- 页眉「科目 — Final Examination (Mock Paper N) • Shihezi University」，页脚 Page x of y，卷尾 End of Question Paper。
- 答案册（Answer Key and Marking Guide）：选择题字母表 + 正确选项原文；填空题表格；判断题 T/F (True/False)；
  配对题逐项字母 + L → R 对照；简答 / 论述 / 长答给 Model answer（代码类答案用带左边线的代码块排版）。

## 5. JSON 记录

| 文件 | 内容 |
|---|---|
| `extra-questions.json` | **被剔除的自编补题清单**（Java 64 + Web 31 = 95 题）：每题 qid、题型、考点、题面、答案（配对题为 left→right 配对表）。源码以 `scripts/exam_extra_java.py` / `exam_extra_web.py` 为准。 |
| `bank-coverage.json` | 题库覆盖台账：每科 `bank_total / used_total / coverage_pct / unused_total / unused_by_type`，`unused` 逐题给 qid + 题型 + 题面。 |
| `_selection.json` | 16 套卷的组卷明细：`mode`、`struct`、每套每题的 qid / 题面 / 选项 / 答案 / 来源 / 考点，内嵌 `bank_coverage`。 |
| `question-bank/removed-predicted-questions.json` | **从刷题本剔除的 487 道 AI 预测题存档**（Java 205 + Web 282：逐题 qid / 题型 / 题面 / 选项 / 答案 / 来源）；本目录仿真卷仍从该存档读回预测题组卷。 |

自编题统计（已剔除）：

| 科目 | 配对 | 简答 / 长答 | 论述 | 合计 |
|---|---|---|---|---|
| Java | 28 组 | 31 条 | 5 条 | 64 |
| Web | 19 组 | 12 条 | — | 31 |

## 6. 使用建议

1. 打印 `pdf/` 下对应科目 PDF，严格计时 2 小时闭卷作答。
2. 做完翻到同一 PDF 后半的 Answer Key 自评：选择题 / 判断题 1 分一题，填空 2 分，配对 2 分，简答 / 论述 / 长答按答案要点给分。
3. 8 套刷完 = 覆盖完整题库 93% 左右的题；剩下的 60 题（`bank-coverage.json` 的 `unused`，含预测题）在 `removed-predicted-questions.json` 里可查，或用 `python3 scripts/build_bank_v2.py --with-predicted` 恢复刷题本后按 qid 补掉。
4. 错题用 `_selection.json` 查 qid 回刷题本重刷。

## 7. 重新生成 / 校验

```bash
python3 scripts/build_exam_papers.py            # 题库原题版（默认），读 刷题.html + removed-predicted-questions.json 还原完整题库；写 tex + _selection.json + extra-questions.json + bank-coverage.json
python3 scripts/build_exam_papers.py --with-extra   # 切回含自编补题的完整仿真版
python3 scripts/compile_exam_papers.py          # 两遍 pdflatex，成品拷贝到 exam-papers/pdf/
python3 scripts/audit_exam_papers.py            # 结构 / 分值 / 答案 / 题库一致 / 跨卷不重 / 纯英文 / tex-PDF / JSON 台账
```

当前状态（bank-only）：16 份 PDF 全部编译成功，Overfull \hbox = 0；审计错误 0 条，提示 1 条（上文的判断题 T/F 倾斜）。
