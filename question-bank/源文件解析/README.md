# 源文件解析 · 索引

把工作区里每份原始资料（PDF / docx / txt）解析成 Markdown，方便以后直接检索、背诵、复用。
每份 md 均头注：源文件、页数、题型、题数、是否带答案。

> 解析时间：2026-12-18（2026-12-26 补两份 Sample docx）　｜　共 **12 份 md + 1 份 json**

## 一览表

| 源文件 | 题材 | 题数 | 答案 | 解析文件 |
| :--- | :--- | ---: | :--- | :--- |
| `java/Java MCQs Review Questions.pdf`（12 页） | 单选 | 131 | ❌ 原 PDF 无答案 | [Java_MCQs_Review_pdf.md](Java_MCQs_Review_pdf.md) |
| `java/Object Oriented Programming in Java Question and Answers.pdf`（6 页） | 主观问答题 | 16 | ✅ 带官方答案 | [Java_OOP_Q_A_pdf.md](Java_OOP_Q_A_pdf.md) |
| `java/Java Review - Fill in the blanks - for Final Exam.pdf`（4 页） | 填空 | 64 | ✅ 带官方答案 | [Java_Fill_in_the_blanks_pdf.md](Java_Fill_in_the_blanks_pdf.md) |
| `java/Java Review Questions - True or False.pdf`（3 页） | 判断 | 49 | ✅ 带官方答案 | [Java_True_or_False_pdf.md](Java_True_or_False_pdf.md) |
| `java/Java-题库与答案(1).docx`（528 段·9 章） | 单选 126 / 判断 3 | 129 | ✅ 全部带答案 | [Java_bank_docx.md](Java_bank_docx.md) |
| `web/Web-题库与答案.docx`（460 段·10 章） | 单选 79 / 判断 16 / 填空 3 / 简答 19 | 117 | ✅ 全部带答案 | [Web_bank_docx.md](Web_bank_docx.md) |
| `web/Web_Front_End_Review_Material(2).pdf`（23 页） | 单选 50 / 判断 20 / 填空 20 / 简答 19 | 109 | ✅ 带官方答案 | [Web_Front_End_Review_Material_pdf.md](Web_Front_End_Review_Material_pdf.md) |
| `web/Web_Front_End_Review_Material.pdf`（19 页，旧版） | 同上 | 109 | ⚠️ 仅 2 处答案 | [Web_Front_End_Review_Material_old_pdf.md](Web_Front_End_Review_Material_old_pdf.md) |
| `web/web.txt`（227 B） | 重点章节清单（非题目） | — | — | [Web_web_txt.md](Web_web_txt.md) |
| `java/Sample Java Programming Questions for practice.docx` | 基础编程练习（带完整代码） | 22 | — 代码即答案 | [Java_Sample_Programming_Questions_docx.md](Java_Sample_Programming_Questions_docx.md) |
| `java/Sample Major Java Programming Questions for practice.docx` | 综合编程项目（带完整代码） | 5 | — 代码即答案 | [Java_Sample_Major_Programming_Questions_docx.md](Java_Sample_Major_Programming_Questions_docx.md) |
| `java/Java MCQs Review Questions.pdf` 结构化数据 | — | 131 | — | [Java_MCQs_Review_pdf.json](Java_MCQs_Review_pdf.json) |
| 两份 Sample docx 结构化数据 | — | 27 | — | [Java_Sample_Programming_docx.json](Java_Sample_Programming_docx.json) |

## 入库关系（解析 → 题库）

| 解析文件 | 是否已并入 `刷题.html` | 说明 |
| :--- | :--- | :--- |
| Java_bank_docx.md | ✅ 已并入 | 176 道去重后入教师题库 |
| Web_bank_docx.md | ✅ 已并入 | 同上（含 19 道简答，折叠参考答案 + 自评） |
| Java_True_or_False_pdf.md | ✅ 已并入 | 47 道入 Java 教师题 |
| Java_Fill_in_the_blanks_pdf.md | ✅ 已并入 | 64 道入 Java 教师题（含 6 道多空填空） |
| Web_Front_End_Review_Material_pdf.md | ✅ 已并入（部分） | 未在库的 4 判断 + 17 填空共 21 道已补入 Web 教师题 |
| Java_OOP_Q_A_pdf.md | ✅ 已并入 | 16 道主观题全部并入 Java 教师题（`ty=essay · sub=long`，官方答案作参考答案）；Java 教师 179→195，全库 715→731 |
| Java_MCQs_Review_pdf.md | ✅ 已按原文全部并入 | 131 道单选：**逐字命中 115/131**，余 16 题按 PDF 原文补入 Java 预测题（`pred-java-137~152`，`ty=single`，答案按考点推导）；原 PDF 无官方答案。详见「解析备注」第 8 条 |
| Web_Front_End_Review_Material_old_pdf.md | — | 旧版（无答案），以带答案版为准 |
| Web_web_txt.md | — | 非题目，是老师给的「长题重点章节」清单 |
| Java_Sample_Programming_Questions_docx.md | — | 老师 2026-12-22 新增的 22 道基础**编程题**（写 Java 程序，非选择/配对题型，与现有刷题页题型不兼容），未并入题库；代码全部 javac 通过，适合练习编程大题 |
| Java_Sample_Major_Programming_Questions_docx.md | — | 同上，5 道综合**项目编程题**，未并入题库；代码全部 javac 通过 |

## 解析备注 / 已知坑

1. **Java MCQs Review PDF**：排版为双列/四列选项，按坐标重建。已修正 3 处列归属（原 PDF 的 #33/#55/#62，x 坐标重叠导致）。
2. **Java OOP PDF**：16 道主观题，正文按 Question 切块，bullet（`\uf0a7`）转换成了独立段落；表格内容合并为连续文本（原 PDF 的表格列在纯文本里混在一起）。
3. **两份 docx**：选项被 `<w:br/>` 分隔成多个 run，已按边界拆分 A/B/C/D；判断题按答案 True/False 归类。
4. **Web 复习 PDF**：原文档简答题编号缺第 10 题（共 19 题），已按原样标注。
5. **`web/web.txt`**：原文编号缺 4；第 7 条 Vue.js 是新增考点（现有 731 题库中的 Vue 题来自 Part 2 课件预测题，web.txt 标的两章仍需留意）。
6. **已知不一致（已更正）**：Web FE MCQ #32 "Which property is used to change the background color?" — PDF 标 D（all of the above），库中标 B（background-color）。按 CSS 规范 B 才对（bgcolor 是 HTML 属性），已按 B 更正并在解析 md / 刷题页标注更正说明（教师题库 Q032 也标了 fixwhy）。
7. **预测题 match 答案错位（已更正，2026-12-18 错题审计）**：
   - Java「Match each exception-handling keyword with its role.」旧 `a=["A","B","D","C"]` → try→A(Always executes) 等，正确 `a=["D","B","A","C"]`。
   - Web「Match each HTML document tag with its role.」旧 `a=["A","B","D","C"]` → head→A(Visible page content) 等，正确 `a=["D","A","B","C"]`。
   - 用 `scripts/fix_match_answers.py` 在 `predicted-questions.json` 修正并加 `fixwhy/fixed`，重跑 build + add_predictions 后库内三处（刷题页 / 题库 JSON / MD）同步。
8. **Java MCQs Review PDF 扫描 + 补题（2026-12-18 全库扫描）**：该 PDF 131 道单选逐条比对 Java 题库 391 题（扫描时口径）：
   - **115/131 逐字命中** → 已入库；
   - 余 16 题均为**措辞变体**（选项文本重合 4/4 或 2/4，考点全部在库内，如 `What is unboxing?`↔`What is unboxing in Java?`、`pattern matching for instanceof`↔真题「An Object variable may contain a StudentSummary record…」参考答案 D）；
   - 结论：**无真正缺失的题**。其余 6 份解析 md 也全部逐条比对：Java 填空 64/64、判断 49/49、Web 复习 90/90 命中（4 条差异仅为 `(True / False)` 后缀/HTML 标签剥离/原文拼写「In th context」等归一化差异）。
   - **随后按用户要求把这 16 题按 PDF 原文补进 Java 预测题**（`predicted-questions.json` Java 136→152，全库 731→747，Java 391→407，预测合计 302→318）：`ty=single`、`o` 按 1–4 顺序映射 A–D、`a` 为右上角字母，`src="Java MCQs Review PDF · #<1 基题号> (p.<页码>)"`，`why` 写考点说明；PDF 原文的断句（如 #47 选项 1/3）与 U+2212 减号（#43 选项 2）照抄未改，仅 `why` 里标注。补后自判 747/747 通过、结构审计无新增 issue。

## 相关脚本

| 脚本 | 用途 |
| :--- | :--- |
| `scripts/parse_java_mcq.py` | 解析 Java MCQs Review PDF → JSON |
| `scripts/parse_docx_bank.py` | 解析两份 docx → JSON |
| `scripts/build_bank_v2.py` + `scripts/add_predictions.py` | 重建刷题页（两者都要跑） |
| `scripts/add_java_review_pdfs.py` | 并入两份 Java 复习 PDF |
| `scripts/add_web_fe_review_pdfs.py` | 并入 Web 复习 PDF 漏题（4 判断 + 17 填空） |
| `scripts/add_java_oop_qa.py` | 并入 Java OOP 主观题 PDF（16 道 essay） |
| `scripts/fix_answer_overrides.py` | 人工更正真题答案（raw 里 answerOverride），目前：Web Q36 rowspan 题 A(4) |
| `scripts/fix_background_q.py` | 标注 Web 教师 Q032 背景色题更正说明（答案 B） |
| `scripts/fix_match_answers.py` | 修正预测题 2 道 match 配对题答案错位（Java 异常关键词、Web 文档标签） |
| `scripts/parse_sample_java_docx.py` | 解析两份 Sample docx → Markdown + JSON（按绿色底纹 `w:shd D9F2D0` 切代码块，并用 `javac` 复编译校验） |
