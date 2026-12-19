#!/usr/bin/env python3
"""按复习优先级给预测题库补题（Web 填空/长答/单选薄弱章；配对题补新主题；Java 单选 Ch3/判断/论述）。

幂等：按归一化题干去重，重复运行不会重复插入。
运行：python3 scripts/add_topup_predictions.py
"""
import json
import re

PATH = "/Users/delinger/Desktop/2026 考试/niit/question-bank/predicted-questions.json"
TY_ORDER = ["single", "tf", "blank", "match", "essay"]


def norm(t):
    return re.sub(r"\s+", " ", (t or "").strip().lower())


# --------------------------------------------------------------------------
# Web 新题
# --------------------------------------------------------------------------
WEB_NEW = [
    # ============ Web blank（HTML/CSS/JS 基础，之前 18 道几乎全在 Vue）============
    dict(ty="blank", t="Which HTML5 semantic tag defines navigation links? (Type one word, no brackets)",
         a=["nav"], src="Web Ch1 补盲区", why="HTML5 语义标签"),
    dict(ty="blank", t="Which HTML5 semantic tag defines independent, self-contained content? (Type one word, no brackets)",
         a=["article"], src="Web Ch1 补盲区", why="HTML5 语义标签"),
    dict(ty="blank", t="Which HTML5 semantic tag defines a self-contained item such as a blog post? (Type one word, no brackets)",
         a=["article"], src="Web Ch1 补盲区", why="补同类问法"),
    dict(ty="blank", t="Which HTML5 semantic tag defines introductory content or a group of navigational aids? (Type one word, no brackets)",
         a=["header"], src="Web Ch1 补盲区", why="HTML5 语义标签"),
    dict(ty="blank", t="Which HTML5 semantic tag defines footer content such as author or copyright? (Type one word, no brackets)",
         a=["footer"], src="Web Ch1 补盲区", why="HTML5 语义标签"),
    dict(ty="blank", t="Which HTML5 semantic tag defines the main content of a document? (Type one word, no brackets)",
         a=["main"], src="Web Ch1 补盲区", why="HTML5 语义标签"),
    dict(ty="blank", t="Which CSS property specifies the type of box an element generates (e.g. block, inline, flex)? (Type one word)",
         a=["display"], src="Web Ch2 补盲区", why="CSS 显示属性"),
    dict(ty="blank", t="Which CSS property sets the positioning method of an element (static, relative, absolute, fixed)? (Type one word)",
         a=["position"], src="Web Ch2 补盲区", why="CSS 定位"),
    dict(ty="blank", t="Which CSS property sets the space OUTSIDE an element's border? (Type one word)",
         a=["margin"], src="Web Ch2 补盲区", why="盒模型"),
    dict(ty="blank", t="Which CSS property sets the space INSIDE an element's border? (Type one word)",
         a=["padding"], src="Web Ch2 补盲区", why="盒模型"),
    dict(ty="blank", t="In JavaScript, which operator checks both value and type equality (strict equality)? (Type the operator, two or three chars)",
         a=["==="], src="Web Ch4-2 补盲区", why="JS 严格相等"),
    dict(ty="blank", t="In JavaScript, which operator checks equality after type coercion? (Type the operator)",
         a=["=="], src="Web Ch4-2 补盲区", why="JS 松散相等"),
    dict(ty="blank", t="Which JavaScript keyword declares a block-scoped variable whose value cannot be reassigned? (Type one word)",
         a=["const"], src="Web Ch4-2 补盲区", why="let/const/var"),
    dict(ty="blank", t="Which JavaScript keyword returns the data type of a value, e.g. typeof 5? (Type one word)",
         a=["typeof"], src="Web Ch4-2 补盲区", why="JS 类型检测"),
    dict(ty="blank", t="Which Vue directive binds an HTML attribute to an expression, e.g. v-bind:href? (Type one word)",
         a=["v-bind"], src="Vue Part1 补盲区", why="Vue 指令"),
    dict(ty="blank", t="Which Vue directive conditionally renders an element and removes it from the DOM when false? (Type one word)",
         a=["v-if"], src="Vue Part2 补盲区", why="条件渲染"),
    dict(ty="blank", t="Which Vue directive hides an element with display:none without removing it from the DOM? (Type one word)",
         a=["v-show"], src="Vue Part2 补盲区", why="条件渲染"),
    dict(ty="blank", t="Which jQuery method fades elements out to hidden opacity? (Type one word, no parentheses)",
         a=["fadeOut", "fadeOut()"], src="Web Ch5 补盲区", why="jQuery 特效"),

    # ============ Web single（Ch3 / Ch5 / Ch6 薄弱章）============
    dict(ty="single", t="Which HTML tag defines a table caption shown above the table?",
         o=["<caption>", "<thead>", "<legend>", "<label>"], a=["A"],
         src="Web Ch3 薄弱章", why="表格标签"),
    dict(ty="single", t="Which CSS property collapses the borders between table cells into a single border?",
         o=["border-collapse", "border-spacing", "border-style", "table-layout"],
         a=["A"], src="Web Ch3 薄弱章", why="表格边框合并"),
    dict(ty="single", t="Which CSS property sets the space BETWEEN table cell borders (when not collapsed)?",
         o=["border-spacing", "border-collapse", "padding", "cell-spacing"], a=["A"],
         src="Web Ch3 薄弱章", why="表格间距"),
    dict(ty="single", t="By default, where are table captions positioned?",
         o=["Above the table (top)", "Below the table", "Inside the first row", "To the right of the table"],
         a=["A"], src="Web Ch3 薄弱章", why="caption 默认位置"),

    dict(ty="single", t="Which jQuery method is used to attach one or more event handlers to selected elements?",
         o=["on()", "bind()", "attach()", "listen()"], a=["A"],
         src="Web Ch5 薄弱章", why="jQuery 事件绑定"),
    dict(ty="single", t="Which jQuery method sends an HTTP GET request to load data asynchronously from a server?",
         o=["$.get()", "$.post()", "$.load()", "$.ajaxGet()"], a=["A"],
         src="Web Ch5 薄弱章", why="jQuery AJAX"),
    dict(ty="single", t="Which jQuery method gradually changes the opacity of the selected elements to a given value?",
         o=["fadeTo()", "fadeIn()", "fadeOut()", "fadeToggle()"], a=["A"],
         src="Web Ch5 薄弱章", why="jQuery 特效"),
    dict(ty="single", t="What does the jQuery selector $('.box') select?",
         o=["All elements with class 'box'", "The element with id 'box'", "The first <box> element", "All <box> tags"],
         a=["A"], src="Web Ch5 薄弱章", why="jQuery 选择器"),
    dict(ty="single", t="Which HTML tag creates a drop-down list of predefined options?",
         o=["<select>", "<datalist>", "<option>", "<combobox>"], a=["A"],
         src="Web Ch5 薄弱章 回填原草案", why="表单下拉列表"),
    dict(ty="single", t="Which attribute of <option> defines the value sent to the server when the option is chosen?",
         o=["value", "label", "text", "selected"], a=["A"],
         src="Web Ch5 薄弱章 回填原草案", why="option 的 value"),

    dict(ty="single", t="In a responsive design, which meta viewport value lets the page width match the device width?",
         o=["width=device-width", "width=100%", "width=screen", "width=device"],
         a=["A"], src="Web Ch6 薄弱章", why="响应式设计"),
    dict(ty="single", t="What is the main purpose of a CSS media query?",
         o=["Apply styles only when certain device conditions (screen size, orientation) are met",
            "Load a CSS file faster",
            "Compress images for mobile",
            "Hide CSS from search engines"],
         a=["A"], src="Web Ch6 薄弱章", why="响应式设计"),
    dict(ty="single", t="Which CSS unit is relative to the root element's font size?",
         o=["rem", "px", "%", "pt"], a=["A"], src="Web Ch6 薄弱章", why="响应式单位"),
    dict(ty="single", t="Which CSS unit is relative to the VIEWPORT width?",
         o=["vw", "em", "rem", "px"], a=["A"], src="Web Ch6 薄弱章", why="响应式单位"),

    # ============ Web tf（补 10 道：Vue 指令 + CSS/JS 基础）============
    dict(ty="tf", t="v-show keeps the element in the DOM and simply toggles its display CSS property.",
         o=["True", "False"], a=["A"], src="Vue Part2 补盲区", why="v-show 机制"),
    dict(ty="tf", t="The v-model directive is used for two-way data binding on form inputs.",
         o=["True", "False"], a=["A"], src="Vue Part1 补盲区", why="v-model"),
    dict(ty="tf", t="The .lazy modifier of v-model syncs the input with the data on every keystroke.",
         o=["True", "False"], a=["B"], src="Vue 补盲区", why=".lazy 是 change 时同步"),
    dict(ty="tf", t="The CSS property display:none removes the element from the normal document flow.",
         o=["True", "False"], a=["A"], src="Web Ch2 补盲区", why="display none"),
    dict(ty="tf", t="The CSS property visibility:hidden still reserves the element's space in the layout.",
         o=["True", "False"], a=["A"], src="Web Ch2 补盲区", why="visibility hidden"),
    dict(ty="tf", t="In JavaScript, let and const declarations are block-scoped.",
         o=["True", "False"], a=["A"], src="Web Ch4-2 补盲区", why="let/const 作用域"),
    dict(ty="tf", t="In JavaScript, var declarations are block-scoped like let.",
         o=["True", "False"], a=["B"], src="Web Ch4-2 补盲区", why="var 是函数作用域"),
    dict(ty="tf", t="In JavaScript, the === operator compares values without performing type conversion.",
         o=["True", "False"], a=["A"], src="Web Ch4-2 补盲区", why="严格相等"),
    dict(ty="tf", t="In JavaScript, typeof null returns 'object'.",
         o=["True", "False"], a=["A"], src="Web Ch4-2 补盲区", why="typeof null 历史遗留"),
    dict(ty="tf", t="A CSS rule using a media query must always be placed in an external CSS file.",
         o=["True", "False"], a=["B"], src="Web Ch6 补盲区", why="media query 可放任意位置"),

    # ============ Web match（补 CSS 属性 / Vue 生命周期 / jQuery 方法）============
    dict(ty="match", t="Match each CSS box-model property with its role.",
         L=["margin", "padding", "border", "box-sizing"],
         R=["Space outside the border", "Space between content and border", "Line drawn around the padding", "Controls whether width includes padding and border"],
         a=["A", "B", "C", "D"],
         src="Web Ch2 配对补盲区", why="盒模型 + box-sizing"),
    dict(ty="match", t="Match each Vue lifecycle hook with when it runs.",
         L=["created", "mounted", "updated", "unmounted"],
         R=["After the component is destroyed", "After the reactive data is set up", "When the component is inserted into the DOM", "After reactive data causes a re-render"],
         a=["B", "C", "D", "A"],
         src="Vue 生命周期配对补盲区", why="Vue 生命周期"),
    dict(ty="match", t="Match each jQuery method with its action.",
         L=["append()", "prepend()", "fadeIn()", "fadeOut()"],
         R=["Inserts content at the beginning of the selected elements", "Shows matching elements by fading them to opaque", "Inserts content at the end of the selected elements", "Hides matching elements by fading them to transparent"],
         a=["C", "A", "B", "D"],
         src="Web Ch5 配对补盲区", why="jQuery DOM 操作 + 特效"),
    dict(ty="match", t="Match each responsive-design concept with its meaning.",
         L=["viewport", "media query", "rem", "vw"],
         R=["Unit relative to the root font size", "The visible area of the web page", "Unit relative to the viewport width", "Applies CSS only when conditions match"],
         a=["B", "D", "A", "C"],
         src="Web Ch6 配对补盲区", why="响应式设计"),

    # ============ Web essay（长答，之前 19 道全是教师题、无预测题）============
    dict(ty="essay", t="Explain how components communicate in Vue.js (props, $emit, and custom events).",
         a=["props pass data from parent to child (one-way down). In a child component, declare props to receive the values bound by the parent. To send data back, the child calls this.$emit('eventName', payload) to emit a custom event; the parent listens with v-on:eventName (or @eventName) and runs its handler. So data flows down with props and events flow up with $emit. provide/inject can also share data with deep descendants."],
         src="Web 长答预测补盲区", why="Vue 组件通信"),
    dict(ty="essay", t="Explain the difference between v-if and v-show in Vue.js.",
         a=["Both control whether an element is displayed. v-if conditionally renders the element: when the condition is false the element is removed from the DOM entirely, so it is re-created when the condition becomes true. v-show always renders the element but toggles its display CSS property (display:none when false), so the DOM node stays. Use v-if when the condition rarely changes, v-show when it toggles frequently."],
         src="Web 长答预测补盲区", why="v-if vs v-show"),
    dict(ty="essay", t="Explain the difference between hash mode and history mode in Vue Router, and how SPA routing works.",
         a=["A single-page application (SPA) loads one HTML page and updates the view without full page reloads; routing maps URL paths to components on the client side. Hash mode puts the route after '#' (e.g. /#/about); the browser does not send the hash to the server, so no server configuration is needed. History mode uses the HTML5 History API (pushState) so URLs look normal (/about); the server must be configured to fall back to index.html for unknown paths, otherwise refreshing gives 404."],
         src="Web 长答预测补盲区", why="SPA 路由原理"),
    dict(ty="essay", t="Explain event bubbling and event capturing and how event delegation works.",
         a=["When an event fires on an element it propagates in three phases: capture (from document down to the target), target, then bubbling (from the target back up to document). addEventListener's third argument true (or useCapture) listens in the capture phase; false (default) listens in bubbling. Event delegation attaches one listener to a common parent and uses event.target to identify which child triggered it; this reduces the number of listeners and works for dynamically added children."],
         src="Web 长答预测补盲区", why="事件冒泡/捕获与委托"),
    dict(ty="essay", t="Explain debounce and throttling in JavaScript with one example each.",
         a=["Debounce delays the handler until the event has stopped firing for a given time; it is used for search suggestions so the request goes out only after typing pauses. Throttling limits the handler to execute at most once per period; it is used for scroll or resize handlers to avoid running on every event. Both reduce unnecessary calls and improve performance; debounce waits for silence, throttling executes regularly."],
         src="Web 长答预测补盲区", why="防抖/节流"),
    dict(ty="essay", t="Compare var, let and const in JavaScript.",
         a=["var is function-scoped (or global) and hoisted with an initial value of undefined; it can be redeclared and reassigned. let is block-scoped, hoisted but in the temporal dead zone until initialized, and cannot be redeclared but can be reassigned. const is also block-scoped and cannot be reassigned after initialization, but the contents of objects or arrays it holds may still be mutated. Modern code prefers const by default and let when reassignment is needed."],
         src="Web 长答预测补盲区", why="var/let/const 对比"),
    dict(ty="essay", t="Explain the CSS box model and the difference between content-box and border-box.",
         a=["Every element is a box made of content, padding (space inside the border), border, and margin (space outside the border). With box-sizing: content-box (the default), width and height apply to the content only, so padding and border add to the rendered size. With box-sizing: border-box, width and height include padding and border, making layouts easier to predict. Many developers apply border-box globally."],
         src="Web 长答预测补盲区", why="CSS 盒模型"),
    dict(ty="essay", t="Explain the difference between jQuery and plain JavaScript DOM manipulation.",
         a=["Plain JavaScript uses the standard DOM API (document.getElementById, querySelector, addEventListener) directly. jQuery is a library that wraps this API with shorter methods such as $('selector').hide(), .on() and .css(), and it handles browser differences and AJAX with concise syntax. jQuery writes less code and has chaining but adds a dependency; modern browsers support most features natively so vanilla JavaScript is often enough."],
         src="Web 长答预测补盲区", why="jQuery vs 原生 JS"),
    dict(ty="essay", t="Explain why responsive web design is important and list three techniques used to achieve it.",
         a=["Responsive design makes one page adapt to different screen sizes and devices, improving usability and maintenance compared with separate mobile sites. Techniques: (1) the viewport meta tag with width=device-width; (2) media queries that apply CSS only under conditions such as max-width, so layouts stack on small screens; (3) flexible layouts using relative units (%, rem, vw) and flexbox/grid; (4) flexible images with max-width:100%."],
         src="Web 长答预测补盲区", why="响应式设计长答"),
    dict(ty="essay", t="Explain the Vue component lifecycle and name four hook methods.",
         a=["A Vue component goes through: create the instance and set up reactive data, mount the component into the DOM, update it when reactive data changes, and finally unmount it. Common hooks: beforeCreate/created (after data setup), beforeMount/mounted (after the DOM is inserted), beforeUpdate/updated (after re-render), and beforeUnmount/unmounted (cleanup). Use mounted for DOM or data fetching and unmounted for removing timers or listeners."],
         src="Web 长答预测补盲区", why="Vue 生命周期长答"),
    dict(ty="essay", t="Explain how To-Do List functionality is implemented using Vue.js (data, v-for, v-model, and event handling).",
         a=["Keep the to-do items in a reactive array in data, e.g. todos: ['Learn Vue', 'Practice CSS']. Use v-for to render one <li> per todo, v-model on an input to bind the new item text, and v-on:click (or @click) on a button to push the new item with todos.push(newItem) or remove one with splice. The UI updates automatically when the array changes, while v-if can hide the list or a message when it is empty."],
         src="Web 长答预测补盲区", why="Vue 实现待办清单"),
    dict(ty="essay", t="Explain the difference between HTML and HTML5, and list four new HTML5 features.",
         a=["HTML is the markup language for structuring web pages; HTML5 is its modern version. HTML5 adds: (1) semantic elements such as header, nav, section, article and footer; (2) native audio and video elements without plugins; (3) form input types and attributes such as email, date, required and placeholder; (4) the canvas and SVG APIs for graphics; (5) local storage (localStorage/sessionStorage) and better support for web applications. It uses a simpler doctype and parses errors more consistently."],
         src="Web 长答预测补盲区", why="HTML5 新特性"),
    dict(ty="essay", t="Explain CSS specificity and how the cascade determines which declaration wins.",
         a=["When several rules target the same element, the cascade chooses the winner. Inline styles have the highest priority, followed by ID selectors, class/attribute/pseudo-class selectors, and element selectors; the universal selector adds none. The rule with the higher specificity wins; if specificity ties, the later rule in source order wins. !important overrides normal declarations. Inheritance only fills in properties with no declared value."],
         src="Web 长答预测补盲区", why="CSS 优先级与层叠"),
]


# --------------------------------------------------------------------------
# Java 新题
# --------------------------------------------------------------------------
JAVA_NEW = [
    # ============ Java single（Ch3 薄弱章补 8 道；运算符/位运算/三元/字符串）============
    dict(ty="single", t="Which operator has the HIGHEST precedence among these?",
         o=["&&", "||", "+", "=="], a=["C"],
         src="Ch3 运算符补盲区", why="运算符优先级"),
    dict(ty="single", t="What is the result of 7 / 2 in Java when both operands are int?",
         o=["3", "3.5", "4", "3.0"], a=["A"],
         src="Ch3 运算符补盲区", why="整数除法"),
    dict(ty="single", t="What is the result of 7 % 2 in Java?",
         o=["1", "0", "3", "3.5"], a=["A"],
         src="Ch3 运算符补盲区", why="取余"),
    dict(ty="single", t="Which operator is the unsigned right shift in Java?",
         o=[">>>", ">>", "<<", ">>>="], a=["A"],
         src="Ch3 运算符补盲区", why="位运算"),
    dict(ty="single", t="What is the result of the expression (5 > 3) ? 10 : 20 ?",
         o=["10", "20", "true", "5"], a=["A"],
         src="Ch3 运算符补盲区", why="三元运算符"),
    dict(ty="single", t="What is the result of true && false || true in Java?",
         o=["true", "false", "1", "Compile error"], a=["A"],
         src="Ch3 运算符补盲区", why="逻辑与/或优先级"),
    dict(ty="single", t="What is the result of 1 + 2 + \"3\" in Java?",
         o=["\"33\"", "\"123\"", "\"6\"", "Compile error"], a=["B"],
         src="Ch3 字符串补盲区", why="字符串拼接规则"),
    dict(ty="single", t="What does \"Hello\".charAt(1) return in Java?",
         o=["'e'", "'H'", "'l'", "\"e\""], a=["A"],
         src="Ch3 字符串补盲区", why="charAt 索引从 0 开始"),

    # ============ Java tf（补 6 道）============
    dict(ty="tf", t="In Java, a static method can access instance variables directly using this.",
         o=["True", "False"], a=["B"], src="Ch4 补盲区", why="static 无 this"),
    dict(ty="tf", t="An interface can contain default and static methods with a body.",
         o=["True", "False"], a=["A"], src="Ch4 补盲区", why="现代接口"),
    dict(ty="tf", t="A class can extend more than one class in Java.",
         o=["True", "False"], a=["B"], src="Ch4 补盲区", why="单继承"),
    dict(ty="tf", t="In Java, a local variable declared with var can be reassigned to a value of a different type.",
         o=["True", "False"], a=["B"], src="Ch2 补盲区", why="var 类型确定"),
    dict(ty="tf", t="The switch statement requires a default label to compile.",
         o=["True", "False"], a=["B"], src="Ch2 补盲区", why="default 可选"),
    dict(ty="tf", t="In a method declaration, the throws clause declares the exceptions the method may let propagate.",
         o=["True", "False"], a=["A"], src="Ch6 补盲区", why="throws 声明"),
    dict(ty="tf", t="A subclass constructor must call its superclass constructor before any other statement.",
         o=["True", "False"], a=["A"], src="Ch4 补盲区", why="super 先于其他语句"),
    dict(ty="tf", t="The String class is mutable, so its characters can be changed after creation.",
         o=["True", "False"], a=["B"], src="Ch3 补盲区", why="String 不可变"),
    dict(ty="tf", t="A HashMap allows duplicate keys.",
         o=["True", "False"], a=["B"], src="Ch7 补盲区", why="HashMap 键唯一"),
    dict(ty="tf", t="An ArrayList can be indexed by position and allows duplicate elements.",
         o=["True", "False"], a=["A"], src="Ch7 补盲区", why="ArrayList 特性"),

    # ============ Java match（补 2 道新主题）============
    dict(ty="match", t="Match each Java type with its category or use.",
         L=["String", "StringBuilder", "StringBuffer", "LocalDate"],
         R=["Mutable and thread-safe string buffer", "Immutable sequence of characters", "Date without a time component", "Mutable string builder for loops"],
         a=["B", "D", "A", "C"],
         src="Java 配对补盲区", why="String 家族 + 时间类型"),
    dict(ty="match", t="Match each List/Map method with its behavior.",
         L=["add()", "get()", "remove()", "put()"],
         R=["Returns the value at the given index", "Adds an element to the list", "Stores a key-value pair in a Map", "Deletes the element at the given index"],
         a=["B", "A", "D", "C"],
         src="Java 配对补盲区", why="集合常用方法"),
    dict(ty="match", t="Match each access modifier with its visibility.",
         L=["public", "private", "protected", "default (no modifier)"],
         R=["Same package only", "Same package and subclasses (any package)", "Everywhere", "Same class only"],
         a=["C", "D", "B", "A"],
         src="Java 配对补盲区", why="访问修饰符复习"),

    # ============ Java essay（补 2 道新角度）============
    dict(ty="essay", t="Compare Comparable and Comparator in Java, and when each is used.",
         a=["Comparable is an interface implemented by the class itself; it defines one natural ordering with compareTo(T other) and lets objects be sorted with Collections.sort(list) or Arrays.sort. Comparator is a separate functional interface with compare(T a, T b), supplied from outside; it allows multiple different orderings (e.g. by name, by age) without modifying the class and works with sort(list, comparator) or stream.sorted(comparator)."],
         src="试卷题型对齐 · Essay 补盲区", why="Comparable vs Comparator"),
    dict(ty="essay", t="Explain the difference between extending the Thread class and implementing the Runnable interface for creating threads.",
         a=["To create a thread in Java you can extend Thread and override run(), or implement Runnable and pass the Runnable into a Thread object. Implementing Runnable is generally preferred: the class can still extend another class, the task and the thread are separated, and the same Runnable can be shared by several threads. Both need start() (not run()) to create a new thread of execution."],
         src="试卷题型对齐 · Essay 补盲区", why="Thread vs Runnable"),
]


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)

    subjects = {s["key"]: s for s in data["subjects"]}
    added = {}
    for key, news in (("Web", WEB_NEW), ("Java", JAVA_NEW)):
        subj = subjects[key]
        seen = {norm(q["t"]) for q in subj["questions"]}
        before = len(subj["questions"])
        n = 0
        for q in news:
            nt = norm(q["t"])
            if nt in seen:
                print(f"[skip] {key} duplicate: {q['t'][:60]}")
                continue
            seen.add(nt)
            subj["questions"].append(q)
            n += 1
        added[key] = {"before": before, "after": len(subj["questions"]), "added": n}

    # 类型计数校验
    for key, subj in subjects.items():
        tc = {}
        for q in subj["questions"]:
            tc[q["ty"]] = tc.get(q["ty"], 0) + 1
        added[key]["types"] = tc

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(json.dumps(added, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
