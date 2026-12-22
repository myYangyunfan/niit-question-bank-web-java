# 期末仿真卷（Java 8 套 + Web 8 套）

纯英文仿真期末卷，LaTeX（pdflatex）排版，每套满分 100 分，卷末附独立答案册与评分说明。
题面、作答、答案全部英文；每套正卷与答案册同一 PDF（正卷在前，答案册从新页开始）。

## 1. 成品位置

| 科目 | 正卷（tex） | 成品 PDF |
|---|---|---|
| Java Programming | `Java/Java-Mock-Paper-1..8.tex` | `pdf/Java-Mock-Paper-1..8.pdf`（10–11 页） |
| Web Technology | `Web/Web-Mock-Paper-1..8.tex` | `pdf/Web-Mock-Paper-1..8.pdf`（9–10 页） |

`_selection.json` 是组卷结果明细（每套每题的 qid、题干、选项、答案、来源、考点标签），可用来查「某题来自题库哪一条」。

## 2. 每套结构（与文件夹里的题型结构图一致）

**Java Programming**

| 节 | 题型 | 题数 | 每题 | 小计 |
|---|---|---|---|---|
| 1 | Multiple Choice Questions | 20 | 2 | 40 |
| 2 | Fill in the Blanks | 5 | 2 | 10 |
| 3 | True or False | 6 | 2 | 12 |
| 4 | Match the Following | 6 | 2 | 12 |
| 5 | Descriptive Questions | 5 | 2 | 10 |
| 6 | Essay Questions | 4 | 4 | 16 |
| | **Total** | **46** | | **100** |

> 结构图上 Java 的 TF / Match 两栏印着 Total 10，与题数 6 矛盾；卷面严格保持结构图的题数（6 题），
> 每题 2 分改为 12 分 / 12 分，论述题 4×4，使总分正好 100。每份卷首用斜体注明该口径。

**Web Technology**

| 节 | 题型 | 题数 | 每题 | 小计 |
|---|---|---|---|---|
| 1 | Multiple Choice Questions | 20 | 2 | 40 |
| 2 | Fill in the Blanks | 5 | 2 | 10 |
| 3 | True or False | 5 | 2 | 10 |
| 4 | Match the Following | 5 | 2 | 10 |
| 5 | Long Questions | 6 | 5 | 30 |
| | **Total** | **41** | | **100** |

## 3. 仿真要素

- 卷首：SHIHEZI UNIVERSITY / School of Information Science and Technology • Software Engineering (NIIT)、
  科目与 Mock Paper N、2025–2026 学年第一学期、Time Allowed: 2 Hours、Total Marks: 100、
  Candidate Name / Student ID / Class 填空线。
- Instructions 6 条（含 "All answers must be written in English"）、Section × Question Type × 题数 × 每题分值 × 小计 的分值表。
- 六大 / 五大题：Section 标题带题数与分值；选择题选项 A–D 两列；填空题空线；判断题 True/False + 答题线；
  配对题 Column A / Answer / Column B 三栏表；简答与论述题留作答空白（2.3–5.6 cm）。
- 页眉「科目 — Final Examination (Mock Paper N) • Shihezi University」，页脚 Page x of y，卷尾 End of Question Paper。
- 答案册（Answer Key and Marking Guide）：选择题字母表 + 正确选项原文；填空题表格；判断题 T/F (True/False)；
  配对题逐项字母 + L → R 对照；简答 / 论述 / 长答给出 Model answer（代码类答案用带左边线的代码块排版）。

## 4. 题源与去重

16 套共 736 题（Java 368 + Web 328），跨卷零重复（qid 与题干双向校验）。

| 科目 | 真题 | 教师题 | 预测题 | 自编补题 | 合计 | 考点标签 |
|---|---|---|---|---|---|---|
| Java | 33 | 130 | 144 | 61 | 368 | 46 种 |
| Web | 30 | 89 | 178 | 31 | 328 | 33 种 |

- 题库题逐题与 `question-bank/刷题.html` 核对：题干、选项集合、选项打乱后的正确答案指向、配对映射、主答文本全部一致。
- 教师长答原答案含中文的（Web tchr-web-090..108）用 `scripts/exam_extra_web.py` 的 `WEB_OVERRIDES` 换成等价英文答案；
  Java `pred-java-140` 的选项在题库中被 PDF 解析截断，用 `JAVA_OVERRIDES` 恢复完整 4 项并校正答案。
- 自编补题只用于填题库缺口（保证 8 套每节题量都够且考点分散）：
  Java 28 组配对 + 31 条简答 + 5 条论述；Web 19 组配对 + 12 条长答。题号 `exam-java-mNN / dNN / eNN`、`exam-web-mNN / lNN`。
- 组卷策略：同卷避免近似题干（相似度 0.72 以上），同考点越少越优先，各卷题量均衡；选择题选项打乱并重算答案字母，
  自编配对题右列打乱并推导答案字母；判断题按 T/F 平衡（Java 3+3；Web 奇数套 3T2F、偶数套 2T3F）。

## 5. 使用建议

1. 打印 `pdf/` 下对应科目 PDF，严格计时 2 小时闭卷作答。
2. 做完后翻到同一 PDF 后半的 Answer Key 自评：选择题 2 分一题，简答 / 论述按答案要点给分。
3. 错题回到 `question-bank/刷题.html` 用 qid 搜同题重刷（`_selection.json` 可查 qid）。

## 6. 重新生成 / 校验

```bash
python3 scripts/build_exam_papers.py      # 组卷，写 exam-papers/{Java,Web}/*.tex 与 _selection.json
python3 scripts/compile_exam_papers.py    # 两遍 pdflatex，成品拷贝到 exam-papers/pdf/
python3 scripts/audit_exam_papers.py      # 结构 / 分值 / 答案 / 题库一致性 / 跨卷不重题 / 纯英文 / tex-PDF
```

当前状态：16 份 PDF 全部编译成功，Overfull \hbox = 0；审计错误 0 条，提示 1 条
（Java Mock Paper 4 同时出现 autoboxing 填空与 unboxing 判断，属同一知识点正反两面，非重复题）。
