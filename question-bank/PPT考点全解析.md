# NIIT Java & Web 课件考点全解析

> 解析时间：2026-12-17　｜　素材：`web/PPT`（8 个）+ `java/ppt`（8 个）共 **16 个课件、427 张幻灯片、约 23 万字符**（Java 234 页 + Web 193 页）
> 方法：解包 OOXML 逐页提取文字/表格（中英双语原文），再与题库 105 道题做「原文定位 + 词频映射」双向校验。
> 结论先行：**Java 题库 60 题几乎全部出自 PPT 的 "Just a Minute" 随堂练习页；Web 45 题考的是 HTML/CSS 标签记忆，绝大多数能在 PPT 找到出处，但有 2 处盲区 PPT 没讲。**

---

## 〇、核心结论（先看这个）

| # | 发现 | 数据支撑 |
| :-- | :-- | :-- |
| 1 | **Java 考的就是 PPT 随堂题**。每题都能定位到某章的 Just a Minute 页，题干几乎是原题改写 | 60 题中 40+ 题题干原文可在 PPT 精准命中（如 Q4→Ch2#p32、Q26→Ch3#p15、Q50→Ch5#p14、Q58→Ch6#p25） |
| 2 | **Web 考标签，不考框架**。45 题里 44 题是 HTML 标签 / CSS 属性 / 选择器记忆，Vue/jQuery 两个大章几乎不考代码 | Vue 章 18 页、jQuery 16 页，题库仅映射 0~1 题；反而 HTML 标签散落各章被反复考 |
| 3 | **两处盲区：PPT 没讲但考了** | `git init`（Java Q8）在 Java 全文出现 **0 次**；`text-transform`（Web Q28）在 Web 全文出现 **0 次**。必须额外背 |
| 4 | **Java 第 7 章（集合/泛型/Stream）未被考过**，但 PPT 讲得很细 | 60 题无一道考 List/Set/HashMap/Lambda/Stream；“未考”≠“不考”，是下次最可能的出题点 |

**复习策略**：Java 死磕各章 Just a Minute；Web 死磕标签速查表（第一节）；盲区单独背；Java Ch7 集合作为预防性复习。

---

## 一、Java 部分（8 个课件）

### 章节 → 题目分布

| 课件（Chapter） | 题量 | 题号 | 出题密度 |
| :-- | :-- | :-- | :-- |
| Introduction to Java - Part1（Java 导论/架构/JDK/对象） | 9 | Q1,Q2,Q3,Q5,Q6,Q7,Q9,Q10,Q11 | 🔥 高 |
| Chapter 2 - Java Fundamentals（语法/变量/运算符/控制流/循环） | 11 | Q4,Q12~Q20,Q44 | 🔥🔥 最高 |
| Chapter 3 - Arrays, Strings & Utility（数组/字符串/包装类/时间/regex） | 10 | Q21~Q27,Q29,Q30,Q31 | 🔥 高 |
| Chapter 4 - OOP（类对象/封装/继承/多态/抽象接口） | 10 | Q28,Q32~Q40 | 🔥🔥 最高 |
| Chapter 5 - Modern Java（enum/record/sealed/模式匹配/内部类/模块） | 9 | Q41,Q42,Q43,Q45,Q46,Q48,Q49,Q50,Q51 | 🔥 高 |
| Chapter 6 - Exception（异常/防御式编程/JUnit） | 10 | Q47,Q52~Q60 | 🔥🔥 最高 |
| Chapter 7 - Collections/Generics/Stream（集合/泛型/函数式） | **0** | —（PPT 有讲，题库暂无） | ⚠️ 潜在考点 |
| Constructors（Part2 构造器） | 并入 Ch4 | Q33 | — |
| ⚠️ 盲区（PPT 未讲） | 1 | Q8（git init） | 教材考点 |

> 合计 9+11+10+10+9+10+1 = **60 题**，与题库一致。

---

### Chapter 2 · Java 基础（出题最多，11 题）

**PPT 核心考点**（以下概念 PPT 均有中英对照定义）：

1. **关键字 vs 标识符**：关键字（keyword）是保留字，有预定义含义，不能作变量名（class/public/static/void/int/if/else/switch/for）；标识符由程序员命名，**Java 区分大小写**（studentName ≠ StudentName ≠ STUDENTNAME）。→ Q12、Q13
2. **变量与常量**：变量是有名字的内存位置，值可变；**常量用 `final` 声明，赋值后不可再改**。→ Q14
3. **var 类型推断**：局部变量的 `var` 由编译器根据赋值推断类型，不等于无类型。
4. **原始类型与包装类**：byte/short/int/long/float/double/char/boolean；包装类 Integer/Double/Character/Boolean 是对象版本，用于集合和工具方法。
5. **自动装箱/拆箱**：装箱 = 原始值自动转包装对象；拆箱 = 包装对象自动转回原始值。→ Q15
6. **运算符与优先级**：判等用 `==`（不是 `=`）；括号可明确顺序。→ Q16
7. **输入输出**：`System.out.println()` 输出；`Scanner` 读键盘，需 `import java.util.Scanner`，`nextLine()/nextInt()/nextDouble()/nextBoolean()`；混用 nextInt() 与 nextLine() 要小心缓冲区残留换行符。→ Q17、Q18
8. **类型转换**：int→double 自动（widening 扩展，无数据丢失）；double→int 需强制转换，**89.75 转 int 得 89（直接截断小数，不四舍五入）**。→ Q19、Q44
9. **控制流**：if / if-else 按条件执行；switch 从多个固定选项选一，**无 case 匹配时执行 `default`**；现代 switch 表达式用箭头 `->`，通常无需 break。→ Q20
10. **循环**：for / while / do-while；**do-while 保证循环体至少执行一次**（先执行后判断）；嵌套循环内层对外层每次都完整跑一遍（外3内5=15次）。→ Q4
11. **菜单程序**：do-while + switch 是控制台菜单常用组合。

### Chapter 3 · 数组、字符串与工具类（9 题）

1. **数组**：值数量已知且同类时用数组；索引从 **0** 开始，最后一个是 `length - 1`；大小创建后固定。→ Q21
2. **一维/二维数组**：一维单行；二维按行列，适合表格数据。`int[][] marks={{60,70},{80,90}}`，`marks[1][0] = 80`（第一个索引选行，第二个选列）。→ Q22、Q23
3. **遍历/排序**：遍历用 for 循环（长度已知）；`Arrays.sort(marks)` 升序后，**最大值在 `marks[marks.length-1]`**（不是 length，会越界）。→ Q24、Q25
4. **String 不可变**：内容创建后不可改，看似修改其实生成新 String。常用方法 `trim() / length() / contains() / startsWith() / equals() / equalsIgnoreCase()`。判断 "cse" 是否是 CSE（忽略空格大小写）→ `trim().equalsIgnoreCase("CSE")`。→ Q26
5. **StringBuilder / StringBuffer**：循环内反复拼接文本用 StringBuilder（可变、单线程足够）；StringBuffer 方法同步。
6. **文本块（Text Block）**：三个双引号 `"""` 写多行字符串，适合多行 SQL/JSON/HTML。→ Q30
7. **包装类解析**：`Integer.parseInt()` / `Double.parseDouble()` / `Boolean.parseBoolean()`。文本 "82.5" 转 double 用 `Double.parseDouble("82.5")`。→ Q27
8. **java.time**：`LocalDate`（仅日期）/`LocalTime`（仅时间）/`LocalDateTime`（两者）；`DateTimeFormatter` 按模式格式化，**2026-07-15 → "15-Jul-2026" 用 `dd-MMM-yyyy`**。→ Q29
9. **正则**：regex 检查文本是否符合结构（注册号、手机号、邮箱、课程码）；`String.matches(regex)` 判断是否匹配。→ Q31

### Chapter 4 · 面向对象（10 题）

1. **类与对象**：类 = 描述字段（数据）和方法（行为）的蓝图；对象 = 从类创建的实例，各有自己的字段值。→ Q32
2. **new 运算符**：在堆内存创建对象并返回引用；引用变量不是对象本身。→ Q37
3. **构造器**：创建时初始化对象；默认构造器无参；参数化构造器传值；**构造器重载 = 同类多个构造器、参数列表不同**。→ Q33
4. **this / super**：`this` 指当前对象（区分同名字段与参数）；`super` 调用父类构造器或访问父类行为。→ Q28
5. **封装**：数据与操作数据的方法放一起并控制访问；字段 private + public getter/setter；好处是**可在赋值前做校验**（如 `setAttendancePercentage()`）。→ Q34
6. **包与访问修饰符**：package 声明必须匹配文件夹路径；import 跨包用类；**public 跨包可访问，private 仅同类内可见**。跨包读私有字段 → 用 model 类提供的 public getter。→ Q38、Q40
7. **继承**：`extends` 继承父类字段方法；superclass/subclass。→ Q39
8. **重载 vs 重写**：重载 = 同名不同参数列表（同类）；重写 = 子类用相同签名重定义父类方法。
9. **多态**：一个引用类型指向不同对象类型，运行时方法取决于实际对象。→ Q36
10. **抽象与接口**：abstract 类/方法定义通用规则但部分行为交给子类；接口定义类承诺实现的行为，现代接口可含 default/static/private 方法。类/抽象类/接口的选择：能直接建完整对象→类；有公共实现但部分要子类给→抽象类；定义一种能力→接口。

### Chapter 5 · 现代 Java 特性（9 题）

1. **enum 枚举**：一组固定的命名常量；值必须从已知列表选时用枚举（如 NEW/UNDER_REVIEW/APPROVED/REJECTED）。→ Q41、Q46
2. **record 记录**：紧凑类型，建模**不可变数据**，适合纯存值、无复杂行为的数据载体/DTO。→ Q43、Q48
3. **sealed 密封类**：限制哪些类能继承它（permitted subclasses）；子类必须声明 final/sealed/non-sealed。→ Q42、Q49
4. **instanceof 模式匹配**：`value instanceof StudentSummary summary` —— 检查类型的同时创建该类型变量，省去单独转型。→ Q50、Q51
5. **switch 模式匹配**：按运行时类型选择行为，对密封类层次特别安全（编译器能推断允许的子类）；记录模式可在匹配时提取组件值。
6. **类型转换**：原始类型转换（int/double/char）；对象转换用于继承层次，**调用子类特有方法前先用 instanceof 模式匹配**。→ Q44
7. **内部类**：定义在另一个类内的类；常规/静态/局部/匿名；**局部内部类声明在方法内**。→ Q45
8. **模块 JPMS**：`module-info.java` 描述模块；`exports eduserve.model;` 导出包供其他模块用，`requires` 依赖其他模块。

### Chapter 6 · 异常、防御式编程与单元测试（11 题）

1. **异常 vs 错误**：Error = 运行时环境严重问题（如内存不足）；Exception = 应用代码可预见/报告/处理的情况。→ Q52（文本转 int 含字母 → NumberFormatException）
2. **受检 vs 非受检**：受检异常编译器强制处理或声明；非受检由编程错误/无效运行时条件引起，编译器不强制。
3. **try-catch-finally**：try 放可能异常的代码；catch 处理特定异常；**finally 放无论是否异常都要执行的清理代码**。→ Q53、Q47
4. **throw vs throws**：`throw` 在方法内抛出异常对象；`throws` 在方法声明表示可能向调用者传播异常。→ Q54
5. **自定义异常**：通用异常不能清楚描述业务规则失败时定义。
6. **try-with-resources**：自动关闭实现 AutoCloseable 的资源（如 BufferedReader/流/数据库连接），减少清理错误。→ Q55、Q60
7. **防御式编程 + Optional**：处理数据前检查假设；Optional 是可能含值也可能为空的容器，明确表示"值缺失"，鼓励安全处理（不应用它替代每个字段）。→ Q56、Q59
8. **防御性输入验证**：在构造函数/setter/服务方法中校验（如科目数必须 > 0）。
9. **JUnit 5**：断言（assertion）检查条件是否为真，`assertEquals` 判等；测试用例遵循 **Arrange-Act-Assert（AAA）** 三段式；测试类放 `src/test/java`，应用类放 `src/main/java`。→ Q57、Q58

### Chapter 7 · 集合、泛型与函数式（⚠️ 题库暂无，预防性复习）

PPT 讲得很细，但目前 60 题无一道考这里。**下次最可能新增出题**，重点：
- Collection 根接口；List（有序可重复）/Set（唯一）/Map（键值对，不继承 Collection）/Queue（按等待顺序处理）：去重选 **Set**，按键查找选 Map。
- ArrayList（快速随机索引访问）、HashSet（唯一、不保证顺序）、TreeSet（有序）、HashMap、TreeMap。
- for-each 简单遍历；**Iterator 可在遍历时安全 remove()**。
- 泛型：`ResultBox<String>` 类型安全；`List<? extends Number>` 用于数字列表求和；`List<?>` 只读场景；**类型擦除**——泛型信息编译时检查、运行时擦除。
- 函数式接口（Predicate/Function/Consumer/Supplier，单抽象方法）；Lambda `average -> average >= 50.0` 表示可传递的条件。
- Stream：中间操作 filter()/map()/sorted()；终端操作 collect()/toList()/forEach()/reduce()；`findFirst()` 返回 Optional（可能无匹配）。

---

## 二、Web 部分（8 个课件）

> Web 题 45 道几乎全是 **HTML 标签 / CSS 属性记忆题**，考点分散在前 4 章；Vue（Ch6）、jQuery（Ch5）、JavaScript（Ch4 Part2）三大章虽有大量 PPT，但题目极少。

### 章节 → 题目分布

| 课件（Chapter） | 题量 | 典型题号 | 说明 |
| :-- | :-- | :-- | :-- |
| Ch1 Part1 - HTML 入门（结构/标签/DOCTYPE/head） | 5 | Q2,Q3,Q9,Q11,Q27 | 基础结构 |
| Ch1 Part2 - HTML 图片/VS Code/meter | 1+ | Q1,Q5,Q13 | 图片标签、快捷键 |
| Ch2 - CSS 样式（选择器/字体/优先级/链接态） | 10 | Q4,Q24,Q25,Q27,Q28,Q31~Q40 | 🔥 最密集 |
| Ch3 - 表格与框架（table/tr/td/th/caption/iframe） | 9 | Q19,Q21,Q23,Q26,Q29,Q30,Q35,Q36,Q39 | 🔥 最密集 |
| Ch4 Part1 - 表单（form/input/select/textarea/datalist） | 1 | Q45 | 考得少 |
| Ch4 Part2 - JavaScript 概述 | 3 | Q7,Q13,Q20 | 标签层面 |
| Ch5 - jQuery（选择器/事件/特效） | 5 | Q8,Q14,Q23,Q25,Q31 | 混淆项多 |
| Ch6 - VueJS（虚拟DOM/指令/组件） | 11* | — | *词匹配误判多，实际不考 Vue 代码 |

### 高频必背：HTML 标签速查（覆盖 25+ 题）

| 考点 | 标签/属性 | 题号 |
| :-- | :-- | :-- |
| 插入图片 | `<img src="...">`，src = 图片源 | Q1、Q20 |
| 图片尺寸 | `width` / `height` 属性 | Q5 |
| 图片格式 | jpg / png / gif 均可 → "All of the above" | Q10 |
| 网页标题 | `<title>` | Q3 |
| HTML 文件扩展名 | `.html` / `.htm` | Q2 |
| 文档版本声明 | `<!DOCTYPE html>` | Q9 |
| 页面内容显示 | `<body>` | Q17 |
| 单行换行 | `<br>` | Q7 |
| 加粗 | `<b>` | Q8 |
| 标题标签 | h1~h6，共 **6** 个 | Q16 |
| 定义区段 | `<div>` | Q19 |
| 创建菜单/导航 | `<nav>` | Q14 |
| 有序列表 | `<ol>` | Q42 |
| 超链接 URL | `href` 属性 | Q18 |
| 超链接跳转 | `<a>` 标签 | Q15 |
| 基础 URL | `<base>` | Q11 |
| 视频嵌入 | `<video>` | Q6 |
| 计量/进度条 | `<meter>` / `<progress>` | Q12 |
| 客户端脚本失效时替代内容 | `<noscript>` | Q41 |
| 添加 JavaScript | `<script>` | Q44 |
| 链接外部 CSS | `<link href="...">` | Q43 |
| 内嵌 CSS | `<style>` | Q27 |
| VS Code 注释快捷键 | `Ctrl + /` | Q13 |

### 高频必背：CSS 速查（覆盖 15+ 题）

| 考点 | 答案 | 题号 |
| :-- | :-- | :-- |
| 实现 CSS 的方式数 | **3 种**（inline / internal / external） | Q24 |
| 内联样式 | `style` 属性 | Q4 |
| class 选择器属性 | `class` | Q25 |
| ID 选择器符号 | `#` | Q37 |
| 分组选择器符号 | `,`（逗号） | Q40 |
| 优先级最高 | **Inline Style**（内联 > 内部 > 外部） | Q33 |
| 字体类型 | `font-family` | Q32 |
| 斜体 | `font-style` | Q31 |
| 文字颜色 | `color` | Q38 |
| 大小写转换 | `text-transform` ⚠️ 盲区 | Q28 |
| 列表项目符号样式 | `list-style-type` | Q45 |
| 改变列表类型 | `list-style` | Q34 |
| 超链接状态顺序 | `a:link → a:visited → a:hover → a:active`（LoVe HAte） | Q22 |

### 高频必背：表格与框架（覆盖 9 题）

| 考点 | 答案 | 题号 |
| :-- | :-- | :-- |
| 表头单元格 | `<th>` | Q21、Q26 |
| 列内容单元格 | `<td>` | Q29 |
| 表格标题 | `<caption>` | Q35 |
| 合并 4 行 | `rowspan="4"` | Q36 |
| 表格内边距（内容与边框间距） | `padding` | Q30 |
| 表格边框与文字颜色 | `border-color` / `color` | Q39 |
| 框架嵌入页面 URL | `src` 属性（`<iframe src="...">`） | Q23 |
| 定义区段 | `<div>` | Q19 |

### Web 盲区（PPT 没讲，必须额外背）

| 考点 | 题号 | PPT 情况 |
| :-- | :-- | :-- |
| `text-transform`（控制文本大小写） | Q28 | Web 全文出现 **0 次**，PPT 完全没讲 |
| `<video>` 嵌入 mp4 | Q6 | PPT 只讲了 `<img>`，未展开 video/audio 媒体标签 |
| `<br>` 换行、`<ol>` 有序列表、`text-transform` | Q7、Q42、Q28 | 属通用 HTML 基础，PPT 未在对应页系统列出 |

---

## 三、两张高频速记卡（考前 10 分钟扫一遍）

**Java 易错点**
1. do-while 至少执行一次；switch 无匹配走 default。
2. 89.75 → int 是 **89**（截断非四舍五入）；int→double 自动扩展无需强转。
3. `Arrays.sort` 后最大值在 `length-1`；`marks[1][0]` 是先选行。
4. String 不可变；"cse" 判断用 `trim().equalsIgnoreCase()`。
5. `dd-MMM-yyyy` 格式化日期；多行文本用文本块 `"""`。
6. 构造器重载 = 同名不同参数；封装 = private 字段 + getter/setter；跨包读私有字段用 public getter。
7. enum 固定常量 / record 不可变 DTO / sealed 限制继承 / instanceof 模式匹配省转型。
8. finally 做清理；try-with-resources 自动关资源；JUnit 用 assertEquals，AAA 三段式。
9. ⚠️ 盲区：git init、Git 工作区概念（PPT 0 次出现）。

**Web 易错点**
1. 图片 `<img src>` + `width/height`；格式 jpg/png/gif 全支持。
2. CSS 三种方式；优先级 inline > internal > external；ID 用 `#`，class 用 `.`，分组用 `,`。
3. 超链接四态顺序 LoVe HAte（link/visited/hover/active）。
4. 表头 `<th>`、标题 `<caption>`、合并行 `rowspan`、间距 `padding`。
5. ⚠️ 盲区：`text-transform`（大小写）、`<video>`、`<br>`、`<ol>`。

---

## 四、附：证据与复现

- 课件文字提取：解包 pptx（zip + OOXML），按 `presentation.xml` 的 `sldIdLst` 顺序读取，共 427 页（Java 234 + Web 193；含后补 Vue Part 2 则为 463 页 / 17 课件，见第五节）。
- 题目定位：题干原文在当前章 PPT 中以 6~22 词滑窗精确命中（如 Q26 命中 Ch3 第 15 页 = "cse" 那道 Just a Minute 原题）。
- 盲区判定：对全文做关键词计数，`git init` / `text-transform` 均为 0。
- 题库数据：`java-question-bank.json`（60 题）、`web-question-bank.json`（45 题）；刷题页 `刷题.html`。
- 构建脚本：`scripts/build_bank_v2.py`（路径已修正为本地 `niit/question-bank`，可重复运行）。

---

## 五、后补课件：Vue Part 2（2026-12-17 新增）

> 素材：`web/PPT/Chapter 6 - VueJS Introduction- Part 2.pptx`（852 KB，36 页，约 2.08 万字符，无表格、无 Just a Minute）。文件名叫 Part 2，实际内容是 **Chapter 8 VueJs Events + Chapter 9 Conditional Rendering**，是 Vue Part 1 的后半本。

**为什么重要**：此前 Vue 系列只解析了 Part 1，题库里 Vue 相关仅 7 题（且都是 v-bind/v-on/插值等 Part 1 基础）。本课件覆盖的事件修饰符、按键修饰符、自定义事件、条件/列表渲染、过渡动画此前**全是盲区**。

### 考点清单（按页）

| 页 | 考点 | 关键定义/语法 |
| :-- | :-- | :-- |
| 2-3 | Events 基础 | `v-on` 处理事件，`@` 简写；DOM 事件：Submit/keyup/drag/scroll/error/abort/mouseover/mouseout/load |
| 4 | Click 事件 | `v-on:click="add"`；`createApp().mount("#app")` |
| 5-7 | 事件修饰符 | `.once`(只一次)/`.prevent`(阻止默认,如表单/链接)/`.stop`(stopPropagation)/`.capture`/`.self`/`.passive`；用点运算符调用 |
| 8-10 | 按键修饰符 | `v-on:keyup.enter`；`.enter`/`.tab`/`.delete`(含 Backspace)/`.esc`/`.space`/`.up`/`.down`/`.left`/`.right` |
| 11-14 | 自定义事件 | 子组件通知父组件；`$emit('showlanguage', lng)` 调用父方法；`props` 接收父绑定值；`v-for` 遍历数组 |
| 16-21 | 条件渲染 | `v-if`(false 时从 DOM 删除)/`v-else`(自定义 false 分支)/`v-show`(用 `display:none` 隐藏,不删 DOM)——**v-if vs v-show 区别是高频对比点** |
| 22-24 | 列表渲染 | `v-for`；语法 `item in items`，items=源数组，item=元素别名 |
| 27-36 | 过渡与动画 | `<transition name="...">`；类 `v-enter`/`v-enter-active`/`v-leave`/`v-leave-active`，以 name 为前缀(如 `.fade-enter`)；`v-enter-active`/`v-leave-active` 定义 delay/duration/easing；第三方库 Animate.css(CSS)/Velocity.js(JS)；自定义类 `enter-class`/`enter-active-class`/`enter-to-class`(2.1.8+)/`leave-*`，用于外部 CSS 库 |

### 处理

- 新增 **63 道英文预测题**（单选 39 / 多选 8 / 判断 9 / 填空 7），全部带 `src`（PPT 页码）+ `why`（押题理由），已并入 `predicted-questions.json`（Web 100→163）。后续按考试题型图改造时，此批 8 道多选被移除（考卷无多选），现存 55 道（单选 39 / 判断 9 / 填空 7）。
- 去重校验：题干归一化精确匹配 + Jaccard ≥0.85，与真题/已有预测/教师题 **0 重复**；答案字母 0 越界；63 题判分单测 126 项全 PASS。
- 生成脚本：`scripts/add_vue_part2.py`（可重复运行，自动跳过已存在题）。
- 更新后统计：Web 319 题（45 真题 + 166 预测 + 108 教师），全库 **Java 375 + Web 319 = 694 题**（Java 教师题含后补两份复习 PDF 111 道）。
- **2026-12-17 题型对齐考试图**：按用户提供的 Java/Web 试卷结构图改造——移除全部 27 道多选题、新增配对题（Match the Following）、Java 补描述题 12 + 论述题 10、Web 长答题 19。刷题页模拟考试按图组卷计分（Java 单选20+填空5+判断6+配对6+描述5+论述4＝100 分；Web 单选20+填空5+判断5+配对5+长答6＝100 分），侧栏常显试卷结构。改造脚本 `scripts/align_exam_format.py`，旧数据备份在 `question-bank/_backup/`。
- **2026-12-17 并入两份 Java 复习 PDF**：`Java Review - Fill in the blanks - for Final Exam.pdf`（64 道填空，含 6 道多空题）、`Java Review Questions - True or False.pdf`（49 道判断），全部带官方答案；去重后并入 Java 教师题 111 道（2 道与已有真题题干重合跳过），脚本 `scripts/add_java_review_pdfs.py`。刷题页新增多空填空逐空输入与逐空判分。
