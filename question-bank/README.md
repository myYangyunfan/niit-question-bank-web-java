# NIIT 题库（2026 年 9 月起 · Java & Web）

整理时间：2026-12-16　｜　来源：`quiz.niit.com.cn`「已结束考试」

> ## 📌 刷题本当前口径（2026-12-26）
> `刷题.html` 已**剔除全部 487 道 AI 预测题**（`pred-*`：Java 205 + Web 282），只保留「老师给的题」：
> **真题 105**（Java 60 / Web 45）+ **教师题 324**（Java 195 / Web 129）= **429 题**（Java 255 / Web 174）。
> 被剔除的预测题逐题完整存档在 [removed-predicted-questions.json](removed-predicted-questions.json)（qid / 题型 / 题面 / 选项 / 答案 / 来源）。
> - 恢复全部 916 题：`python3 scripts/build_bank_v2.py --with-predicted`（随后 `python3 scripts/add_predictions.py` 同步 MD/JSON）
> - 预测题库存里没有配对/描述题，页内模拟考已按剩余库存配平：Java 单选 20 + 填空 10 + 判断 10 + 长答 4（100 分）；Web 单选 25 + 填空 5 + 判断 5 + 长答 6（100 分）。
> - 下方「统计」等章节保留的是**全量历史口径（916 题）**，描述的是含预测题的完整题库。
>
> **老师 2026-12-22 新增两份 Sample docx（编程题，共 27 道）**：`java/Sample Java Programming Questions for practice.docx`（22 道基础编程题）与 `java/Sample Major Java Programming Questions for practice.docx`（5 道综合项目题），均带完整代码（已逐段 javac 验证通过）。题型为「写 Java 程序」而非选择/填空/配对，**未并入刷题本**，已单独解析到 [源文件解析/Java_Sample_Programming_Questions_docx.md](源文件解析/Java_Sample_Programming_Questions_docx.md) 与 [源文件解析/Java_Sample_Major_Programming_Questions_docx.md](源文件解析/Java_Sample_Major_Programming_Questions_docx.md)（结构化数据见 [Java_Sample_Programming_docx.json](源文件解析/Java_Sample_Programming_docx.json)），可当编程大题练习用。

## 一、收录范围

「已结束考试」共 22 场，其中 **2026-09 起** 且属于 **Java / Web** 的考试共 7 场，全部收录：

| 考试名称 | 日期 | 科目 | 我的成绩 | 官方答案 |
| :--- | :--- | :--- | :--- | :--- |
| SHZU-JAVA-MCPT-SEP26-B1B2 | 2026-09-29 | Java | 20 / 20 | ✅ 已公布 |
| Grade 25 WEB Sep 2026 B1 B2 | 2026-10-09 | Web | 18 / 20 | ✅ 已公布 |
| MCPT-Java-Sep26-B2 | 2026-10-14 | Java | 未考试 | ❌ 未公布 |
| SHZU-JAVA-MCPT-OCT26-B1B2 | 2026-11-06 | Java | 未公布 | ❌ 未公布 |
| G25-Web-Oct-B1B2-ClassTest | 2026-11-06 | Web | 18 / 20 | ✅ 已公布 |
| SHZU-JAVA-MCPT-NOV26-B1B2 | 2026-12-04 | Java | 未公布 | ❌ 未公布 |
| Web-SEP-MonthlyExam-B2-R5J1300163 Keeran | 2026-12-07 | Web | 未考试 | ✅ 已公布 |

其余 15 场为 2026-06 之前的 EFX / CET 英语 / Linux / IT English / Turing 等，不属于 Java、Web，未收录。

## 二、成果文件

| 文件 | 内容 |
| :--- | :--- |
| [刷题.html](刷题.html) | 离线刷题网页（单文件，双击即用，含判分/考试/错题/统计；**2026-12-26 起当前 429 题 = 真题 105 + 教师题 324，预测题已剔除**；题型覆盖单选/填空/判断/简答〔长答〕，填空题支持多空题逐空判分，模拟考按当前库存配平 100 分；题目卡顶部有**复制题目**、**✦ 豆包搜题**、**◈ DeepSeek** 按钮） |
| [current-question-bank.json](current-question-bank.json) | **当前 429 题题库的 JSON 归档**（与 `刷题.html` 的 DATA 逐题一致；`counts` 统计各科/来源/题型；`python3 scripts/export_current_bank.py` 可重新导出） |
| [java-question-bank.md](java-question-bank.md) | Java 题库全量（60 真题 + 205 预测 + 195 教师 = 460 题，历史全量口径） |
| [web-question-bank.md](web-question-bank.md) | Web 题库全量（45 真题 + 282 预测 + 129 教师 = 456 题，历史全量口径） |
| [java-question-bank.json](java-question-bank.json) | Java 全量结构化数据（460 题，含预测题，历史全量口径） |
| [web-question-bank.json](web-question-bank.json) | Web 全量结构化数据（456 题，含预测题，历史全量口径） |
| [teacher-questions.json](teacher-questions.json) | **324 道教师原题源数据**（docx 176 + 两份 Java 复习 PDF 111 + Java OOP 主观题 16 + Web 复习 PDF 21 题，去重后带标准答案，可编辑后再重建） |
| [predicted-questions.json](predicted-questions.json) | **487 道英文预测题源数据**（Java 205 + Web 282；按 PPT 考点/盲区/定义句生成，题型已对齐考试图，可编辑后再重建；**当前未进入刷题本**） |
| [removed-predicted-questions.json](removed-predicted-questions.json) | **被剔除的 487 道预测题完整存档**（2026-12-26 从 `刷题.html` 移除；逐题 qid/题型/题面/选项/答案/来源 + 恢复命令） |
| [PPT考点全解析.md](PPT考点全解析.md) | 17 个课件的考点解析 + 题号映射 |
| [niit搜题助手/](niit搜题助手/) | Chrome/Edge 扩展（**合并版，推荐**）：点「✦ 豆包搜题」或「◈ DeepSeek」→ 优先复用已打开的对应站点标签页，自动填入题目并发送，不再每道题新开窗口（见 [安装说明](niit搜题助手/安装说明.md)） |
| [豆包搜题助手/](豆包搜题助手/) | ⚠️ 旧版独立扩展（已被 `niit搜题助手/` 合并版替代）：装好后点「✦ 豆包搜题」→ 豆包页面自动填入题目并发送（见 [安装说明](豆包搜题助手/安装说明.md)） |
| [deepseek搜题助手/](deepseek搜题助手/) | ⚠️ 旧版独立扩展（已被 `niit搜题助手/` 合并版替代）：点「◈ DeepSeek」后自动填入并发送（见 [安装说明](deepseek搜题助手/安装说明.md)） |
| [raw-questions-2026-12-16.json](raw-questions-2026-12-16.json) | 7 场考试接口原始返回（140 条） |

## 三、统计

- 原始题量：**140** 条（7 场 × 20 题）
- 去重后：**105** 道唯一题目
  - **Java：60 题**，其中 20 题有官方答案（9 月场）；10 月场、11 月场未公布成绩，12 月场（NOV26）已作答但未公布答案
  - **Web：45 题**，全部有官方答案
  - **参考答案补齐（2026-12-17）**：官方未公布答案的 **40 道 Java 真题**（11 月场 OCT26 / 12 月场 NOV26）已补 `refAnswers` + `refWhy` 理由（脚本 `scripts/add_ref_answers.py`，幂等）；另有 2 道教师题（Web Q074/Q075）教师文档自己标注"无完全正确选项/待确认"，也补了参考答案。全库 **694 题现全部可判分**，参考答案题在刷题页标「参考答案 · 官方未公布」徽章并显示理由
- 跨场次重合：
  - `MCPT-Java-Sep26-B2` 与 `SHZU-JAVA-MCPT-SEP26-B1B2` 为同一套 20 题（选项顺序打乱），已合并
  - `Web-SEP-MonthlyExam-B2` 与 `Grade 25 WEB Sep 2026` 重合 15 题，另新增 5 题，已合并
  - 其余场次之间无重合
- 答案一致性：同名题跨场次按选项文本校验，**无冲突**（0 处）
- **补充预测题（2026-12-17，四批共 302 道）**：基于 16+1 个 PPT 的「Just a Minute」随堂题 + 盲区 + 定义句深挖，全英文
  - 第一批 72：Java +43（Ch7 集合/泛型/Stream、&&、StringBuilder、exports、接口静态方法、自定义异常）／Web +29（盲区 text-transform/video/br/ol、CSS 选择器、表单、高频标签）
  - 第二批 136：Java +65（Java 特性/JDK-JRE/构造器规则/大小写敏感/var/类型擦除/widening-unboxing/checked-unchecked/throw-throws/AAA/record/sealed/内部类/this-import-overriding）／Web +71（HTML 全称/静态动态/meta SEO/语义标签/CSS 属性/表格结构/form 属性/input 类型/JS 概念/jQuery 效果/Vue 指令）
  - 第三批 63（Vue Part 2 课件，2026-12-17 追加）：全部 Web +63，来自 `09-【Web·第3轮】VueJS 事件 · 条件渲染（Ch6-2）.pptx`（实为 Ch8 Events + Ch9 Conditional Rendering，36 页）——v-on/@ 简写与 DOM 事件类型、事件修饰符(.once/.prevent/.stop/.capture/.self/.passive)、按键修饰符(.enter/.delete/.esc/方向键)、自定义事件($emit/props/v-for)、条件渲染(v-if/v-else/v-show 区别)、列表渲染(v-for/item in items)、过渡与动画(transition 类/自定义类/animate.css/Velocity.js)。此课件为全新盲区，此前 Vue 相关仅 7 题
  - 第四批（题型对齐考试图，2026-12-17）：按用户提供的 Java/Web 两份试卷结构图改造——**移除全部 27 道多选题**（考卷无此题型），**新增配对题 Match the Following**（Java 18 / Web 18）、Java 描述题 descriptive 12 + 论述题 essay 10、Web 长答题 long 19（教师题转入）。改造脚本 `scripts/align_exam_format.py`，旧数据备份在 `question-bank/_backup/*.before-exam-align.*`
  - 题型分布：单选 / 填空 / 判断 / 配对 / 简答（描述·论述·长答）；已校验：内部 0 重复、与真题 0 高相似（≥75%）、答案字母不越界
  - 预测题非真题，用于冲刺覆盖；源数据见 `predicted-questions.json`
- **并入教师原题（2026-12-17）**：从 `java/Java-题库与答案(1).docx`、`web/Web-题库与答案.docx` 提取的教师题库（带标准答案 + 来源标注），与现有题库按题干归一化精确去重后并入 **176 道新题**
  - Java 68 道（全单选）；Web 108 道（单选 70 / 判断 16 / 填空 3 / **简答 19**）
  - 去重口径：题干归一化精确匹配 + 前 10 词前缀 + Jaccard ≥0.82；9 道高相似题人工复核确认为真重复，无漏删
  - 简答题在刷题页为「折叠参考答案 + 掌握/需复习自评」模式；参考答案含中文讲解与代码块，已处理 `</script>` 转义避免破坏页面
  - **题型对齐考试图**：模拟考试按试卷结构组卷——Java：单选20×2 + 填空5×2 + 判断6×2 + 配对6×2 + 描述5×2 + 论述4×5；Web：单选20×2 + 填空5×2 + 判断5×2 + 配对5×2 + 长答6×5。配对题下拉选择左右映射、按位判分；简答按自评计分
  - 合计题库：**Java 460 / Web 456（共 916 题）**；源数据见 `teacher-questions.json` + `predicted-questions.json`
  - 重建命令：编辑源数据后依次跑 `scripts/build_bank_v2.py` + `scripts/add_predictions.py`（两者均幂等）
  - ⚠️ Java 文档注明 11.06、12.04 试卷未开放回顾，教师题可能不含最新考法
- **并入 Java 复习 PDF（2026-12-17 追加）**：`java/Java Review - Fill in the blanks - for Final Exam.pdf`（64 题）与 `java/Java Review Questions - True or False.pdf`（49 题），均为**带官方答案**的教师复习题
  - 去重后并入 **111 道**（填空 64 + 判断 47；2 道判断题与已有真题题干重合跳过），脚本 `scripts/add_java_review_pdfs.py`（幂等），旧数据备份 `_backup/teacher-questions.before-java-review-pdfs.json`
  - Java 教师题 68 → **179**（单选 68 / 判断 47 / 填空 64）；全库 583 → **694**
  - **新增多空填空题支持**：6 道题含 2–3 个空（`nb` 字段），刷题页逐空一个输入框、逐空判分；单空题沿用备选答案列表（`a` 内可放多个可接受写法，支持 `or` / `|` 分隔；顺带修复了旧版含 `|` 备选与纯符号答案「@」判分失败的问题）

- **并入 Java OOP 主观题 + Web 复习 PDF（2026-12-18）**：补入两份此前未入库的带答案资料
  - `java/Object Oriented Programming in Java Question and Answers.pdf`：16 道主观问答题（JVM/JRE/JDK、JVM 内存区、Autoboxing、控制语句、数组、String/StringBuffer/StringBuilder、重载/重写、接口默认方法、Enum、Sealed、异常五关键字、Optional、集合框架、函数式接口、文件处理、NIO.2）→ 以 `ty=essay · sub=long` 并入教师题（官方答案作参考答案），Java 教师题 179 → **195**
  - `web/Web_Front_End_Review_Material(2).pdf` 漏题补录：4 判断题 + 17 填空题（带官方答案）→ Web 教师题 129 → **150**
  - 全库 **694 → 731**（Java 391 / Web 340），教师题 287 → **324**；脚本 `scripts/add_java_oop_qa.py`（幂等）+ `_backup/teacher-questions.before-java-oop.json`
  - 答案来源全在 `teacher-questions.json`（Java 195 + Web 129），`add_java_oop_qa.py` 已并入 Java 段
- **Java MCQs Review PDF 16 题按原文补入（2026-12-18）**：全库扫描发现该 PDF 131 题里 115 题逐字命中、16 题为措辞变体 → 按用户要求把这 16 题以 PDF 原文补进 Java 预测题（`pred-java-137~152`，`ty=single`，答案按考点推导，`src="Java MCQs Review PDF · #n (p.x)"`）
  - Java 预测 136 → **152**，Java 总 391 → **407**，全库 731 → **747**；PDF 原文的断句/减号照抄（仅 `why` 标注）
- **源文件解析（`question-bank/源文件解析/`）**：每份原始资料（PDF/docx/txt）逐份解析成可检索的 Markdown，共 10 份：
  `Java_MCQs_Review_pdf.md`（131 单选，PDF 无答案）、`Java_OOP_Q_A_pdf.md`（16 主观题）、`Java_Fill_in_the_blanks_pdf.md`（64 填空）、`Java_True_or_False_pdf.md`（49 判断）、`Java_bank_docx.md`（129 题）、`Web_bank_docx.md`（117 题）、`Web_Front_End_Review_Material_pdf.md`（50/20/20/19）、`Web_Front_End_Review_Material_old_pdf.md`（旧版对照）、`Web_web_txt.md`（重点章节清单）、`Java_MCQs_Review_pdf.json`（结构化数据）；另有 `README.md` 索引

## 四、说明

1. 「官方答案」取自平台答卷接口的 `answers` 字段；未公布成绩的场次该字段为空，题库中明确标注「暂无官方答案」，未自行编造。
2. 「我的作答」来自 `userAnswers`，仅本人参加过的场次有值。各场选项顺序可能不同，作答字母仅对应所在场的选项顺序。
3. 未公布成绩的 Java 场次（10 月、11 月）题目来自本人实际作答的试卷，题干与选项均为原题，可用于练习，只是无标准答案可判分。
- **题型缺口补题（2026-12-19）**：按「各题型还能加什么」的评估结论补预测题 **81 道**（Web +58 / Java +23）→ 预测题 318 → **487**（含第二波全覆盖 81 道），全库 747 → **916**（Java 460 + Web 456）
  - Web 填空 +18：HTML5 语义标签（`nav`/`article`/`header`/`footer`/`main`）、CSS `display`/`position`/盒模型、JS `===`/`==`/`const`/`typeof`、Vue `v-bind`/`v-if`/`v-show`、jQuery `fadeOut` —— 此前 Web 填空 18 道几乎全在 Vue，HTML/CSS/JS 是空白
  - Web 单选 +13：Ch3 表格（`<caption>`/`border-collapse`/`border-spacing`/caption 位置）、Ch5 jQuery（`on()`/`$.get()`/`fadeTo()`/选择器/`<select>`/`<option value>`）、Ch6 响应式（viewport/媒体查询/`rem`/`vw`）
  - Web 判断 +10：`v-show`/`v-model`/`.lazy`、`display:none`/`visibility:hidden`、`let`/`const`/`var`/`===`/`typeof null`/media query
  - Web 配对 +5：CSS 盒模型、Vue 生命周期、jQuery 方法、响应式设计概念
  - Web 长答 +13（此前 19 道长答全是教师题、0 预测题）：Vue 组件通信/生命周期、`v-if` vs `v-show`、SPA 路由 hash vs history、事件冒泡与委托、防抖节流、`var/let/const`、盒模型、jQuery vs 原生 DOM、响应式、待办清单、HTML5、CSS 优先级
  - Java 单选 +8（Ch3 薄弱章）：运算符优先级/整数除法/取余/位运算/三元/逻辑优先级/字符串拼接/`charAt`
  - Java 判断 +10：`static` 无 `this`、接口 default/static、单继承、`var` 不可换类型、`switch` default 可选、`throws`、`super`、`String` 不可变、`HashMap` 键唯一、`ArrayList`
  - Java 配对 +2：String 家族 + `LocalDate`、集合 `add/get/remove/put`
  - Java 论述 +2：`Comparable` vs `Comparator`、`Thread` vs `Runnable`
  - 脚本 `scripts/add_topup_predictions.py`（幂等，按归一化题干去重）；备份 `_backup/predicted-questions.before-topup.json`
  - 审计：全库 916 题自判 916/916；结构审计仅 1 条已知误报（Java 57511 `.jav/.JAVA/.class/.java`）；同题干异答案 0；新增题严格结构（single 四选项、tf 选项 True/False、match 4↔4 且答案不重复、essay 答案非空）0 问题
  - 已知取舍：新增单选/判断大多答案偏 A，用刷题页「选项打乱」抵消位置偏差
- **考点全覆盖补题（2026-12-19）**：按「PPT 讲过但题库 0 题」的核查结果再补 **81 道**预测题（Web +57 / Java +24）→ 预测题 487、全库 **916**（Java 460 + Web 456）
  - 覆盖核查方式：读 17 个课件 463 页的幻灯片文字 → 抽出每个知识点 → 在题库题干+选项里搜关键词 → 0 命中的即缺口
  - Web 补齐：`<details>`/`<summary>` 折叠、`<optgroup>`、`line-height`/`letter-spacing`/`background-size`/`z-index`、`localStorage`/`sessionStorage`、`addEventListener`/`querySelector`/`getElementById`、`setTimeout`/`setInterval`（此前 0 题）、`vh` 单位、Vue 虚拟 DOM、`computed`/`methods`/`watch`、`v-html`/`v-text`/`v-once`、组件注册/复用、`float`/`clear`
  - Java 补齐：switch 模式匹配、record pattern、内部类四类（静态/局部/匿名/成员）、widening/narrowing 转换、函数式接口（Predicate/Consumer/Supplier/Function）、`@FunctionalInterface`、`reduce`/`distinct`、方法引用、stream 惰性求值
  - 到此 PPT 明确讲过的考点在题库均有≥1 题；仍无题的只有 PPT 也没讲的（Promise/await、closure、classList、innerHTML、mobile-first）
