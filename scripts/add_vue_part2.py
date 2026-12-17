#!/usr/bin/env python3
"""把 Vue Part 2 (Ch8 Events + Ch9 Conditional Rendering) PPT 的预测题追加到 predicted-questions.json。
可重复运行：按归一化题干去重，已存在的题不会重复追加。
"""
import json
import os
import re

BASE = "/Users/delinger/Desktop/2026 考试/niit/question-bank"
PRED = os.path.join(BASE, "predicted-questions.json")
TEACHER = os.path.join(BASE, "teacher-questions.json")
RAW = os.path.join(BASE, "raw-questions-2026-12-16.json")

SRC = "Vue Part2 PPT"

# 题目：ty / t / o / a / why
Q = [
    # ---- Events Introduction (p2-3) ----
    ("single", "In Vue.js, which directive is added to a DOM element to handle an event?",
     ["v-bind", "v-on", "v-if", "v-for"], ["B"], "p2 v-on 定义句"),
    ("single", "What is the convenient shorthand for the v-on directive?",
     ["#", "@", "$", "&"], ["B"], "p2 @ 简写"),
    ("multi", "Which of the following are common Vue.js DOM events that can be handled? (Select all that apply)",
     ["Submit", "keyup", "mouseover", "render"], ["A", "B", "C"], "p3 事件类型列表"),
    ("blank", "Which shorthand symbol replaces 'v-on:' in a Vue template? (Type one character)",
     [], ["@"], "p2 @ 简写"),
    ("single", "To handle a click on a button in Vue, which template code is correct?",
     ["<button v-on:click='clickHandler'></button>", "<button v-bind:click='clickHandler'></button>",
      "<button v-if:click='clickHandler'></button>", "<button v-for:click='clickHandler'></button>"],
     ["A"], "p2 代码示例"),
    ("single", "In Vue, you can use ____ instead of the v-on directive.",
     ["the @ symbol", "the # symbol", "the $ symbol", "the * symbol"], ["A"], "p2 简写定义"),

    # ---- Click Event (p4) ----
    ("single", "In the click event example, which method is called when the button is clicked?",
     ["add", "total", "num1", "mount"], ["A"], "p4 v-on:click='add'"),
    ("single", "Given num1 = 100 and num2 = 50, what value is assigned to total when add() runs?",
     ["100", "50", "150", "0"], ["C"], "p4 代码运算"),
    ("tf", "In the click event example, the add() method is assigned to the button through v-on:click.",
     ["True", "False"], ["A"], "p4 事件绑定"),
    ("single", "Which Vue method mounts the application to '#app' in the example?",
     ["createApp().mount()", "data()", "methods()", "v-on()"], ["A"], "p4 mount"),

    # ---- Event Modifiers (p5-7) ----
    ("multi", "Which of the following are valid event modifiers available on v-on? (Select all that apply)",
     [".once", ".prevent", ".stop", ".sync"], ["A", "B", "C"], "p5 修饰符列表"),
    ("single", "Which event modifier allows an event to execute only once?",
     [".prevent", ".once", ".stop", ".self"], ["B"], "p5 .once 定义句"),
    ("single", "Which event modifier is used to call event.preventDefault() inside a handler?",
     [".once", ".stop", ".prevent", ".capture"], ["C"], "p5 preventDefault"),
    ("single", "Which event modifier is used to call event.stopPropagation() inside a handler?",
     [".stop", ".once", ".passive", ".self"], ["A"], "p5 stopPropagation"),
    ("tf", "To call an event modifier in Vue, you must add a dot operator before the modifier name.",
     ["True", "False"], ["A"], "p5 点运算符"),
    ("blank", "Which event modifier makes a button clickable only once? (Type one word)",
     [], ["once"], "p5 .once"),
    ("single", "The .prevent modifier is especially useful for preventing which default browser behaviors?",
     ["Animations", "Form submissions and link navigations", "Keyboard input", "CSS transitions"],
     ["B"], "p7 .prevent 用途"),
    ("single", "Which button in the .once example can be clicked only once?",
     ["Just once clickable", "Click Me anytime", "Both buttons", "Neither button"], ["A"], "p6 示例"),
    ("multi", "Which event modifiers relate to capturing, the element itself, and passive listeners? (Select all that apply)",
     [".capture", ".self", ".passive", ".enter"], ["A", "B", "C"], "p5 修饰符 vs 按键修饰符"),
    ("single", "Which event modifier is used when you do not want a link to open its url on click?",
     [".once", ".prevent", ".stop", ".self"], ["B"], "p7 .prevent 例"),

    # ---- Key Modifiers (p8-10) ----
    ("single", "In Vue.js, key modifiers are mainly used when listening for which kind of events?",
     ["Mouse events", "Keyboard events", "Touch events", "Drag events"], ["B"], "p8 按键修饰符定义"),
    ("single", "Which syntax calls a method only when the Enter key is pressed on a textbox?",
     ["v-on:click.enter", "v-on:keyup.enter", "v-on:keyup.esc", "v-bind:keyup.enter"],
     ["B"], "p8 语法"),
    ("multi", "Which of the following are valid key modifiers in Vue.js? (Select all that apply)",
     [".enter", ".tab", ".delete", ".hover"], ["A", "B", "C"], "p10 按键列表"),
    ("single", "Which key modifier reads both the 'Delete' and 'Backspace' keys?",
     [".esc", ".delete", ".tab", ".space"], ["B"], "p10 .delete 注释"),
    ("blank", "Which key modifier is used to respond to the Escape key? (Type one word)",
     [], ["esc"], "p10 .esc"),
    ("multi", "Which arrow-direction key modifiers are available in Vue? (Select all that apply)",
     [".up", ".down", ".left", ".top"], ["A", "B", "C"], "p10 方向键"),
    ("tf", "The keyup.enter modifier calls the handler on every keystroke regardless of which key is pressed.",
     ["True", "False"], ["B"], "p8-9 只在 enter 时触发"),
    ("tf", "The .delete key modifier reads only the Delete key and not Backspace.",
     ["True", "False"], ["B"], "p10 注释"),
    ("single", "What does event.target.value capture in the keyup.enter example?",
     ["The button text", "The textbox input value", "The page title", "The element id"], ["B"], "p8 代码"),

    # ---- Custom Event (p11-14) ----
    ("single", "Custom events are used when we need to tell the ____ that we want to make changes in the child component.",
     ["child component", "parent component", "root DOM", "browser"], ["B"], "p11 定义句"),
    ("single", "Which method is used in the example to call the parent component method?",
     ["$emit", "$on", "$refs", "props"], ["A"], "p14 $emit 定义句"),
    ("single", "In this.$emit('showlanguage', lng), what is lng?",
     ["The event name", "A parameter passed to the parent method", "The component name", "The prop name"],
     ["B"], "p14 参数传递"),
    ("single", "In a child component definition, which property declares the values bound from the parent?",
     ["data", "methods", "props", "template"], ["C"], "p11 props"),
    ("multi", "Which directives are used in the custom-event example template? (Select all that apply)",
     ["v-for", "v-bind", "v-on", "v-model"], ["A", "B", "C"], "p11 模板"),
    ("tf", "In the custom event example, v-for loops over the languages array.",
     ["True", "False"], ["A"], "p13 解释"),
    ("blank", "Which property is used by a child component to receive values from its parent? (Type one word)",
     [], ["props"], "p11 props"),

    # ---- Conditional Rendering (p15-21) ----
    ("single", "Which directive conditionally renders a block only if its expression returns a true value?",
     ["v-show", "v-else", "v-if", "v-for"], ["C"], "p16 v-if 定义句"),
    ("single", "Which directive allows you to customize what happens when a condition is false?",
     ["v-if", "v-else", "v-show", "v-bind"], ["B"], "p18 v-else 定义句"),
    ("single", "What is the key difference between v-if and v-show?",
     ["v-if hides with display:none; v-show removes from the DOM",
      "v-if removes/adds the element in the DOM; v-show toggles display:none",
      "They are identical", "v-show only works with buttons"], ["B"], "p20 区别定义句"),
    ("tf", "When the condition is false, v-if removes the HTML element from the DOM.",
     ["True", "False"], ["A"], "p20 v-if"),
    ("tf", "When the condition is false, v-show removes the HTML element from the DOM.",
     ["True", "False"], ["B"], "p20 v-show 只是 display:none"),
    ("blank", "v-show hides an element by setting its display property to ____. (Type one word)",
     [], ["none"], "p20 display:none"),
    ("single", "Which framework is described as 'a progressive framework for building user interfaces'?",
     ["Angular", "Vue.js", "jQuery", "React"], ["B"], "p16 定义句"),
    ("single", "The core library of Vue.js is focused on which layer only?",
     ["view layer", "data layer", "network layer", "storage layer"], ["A"], "p16 定义句"),
    ("single", "Which conditional-rendering check hides an element with display:none rather than removing it?",
     ["if", "if-else", "show", "for"], ["C"], "p16 show"),

    # ---- List Rendering (p22-24) ----
    ("single", "Which directive is used to render a list of items based on an array?",
     ["v-if", "v-show", "v-for", "v-bind"], ["C"], "p23 v-for 定义句"),
    ("single", "In the v-for syntax 'item in items', what is 'items'?",
     ["An alias for the element", "The source data array", "A CSS class", "A method name"], ["B"], "p23 语法解释"),
    ("single", "In the v-for syntax 'item in items', what does the alias 'item' stand for?",
     ["The source array", "An alias for the array element being iterated", "The index only", "The component name"],
     ["B"], "p23 语法解释"),
    ("blank", "In Vue list rendering, complete the special syntax: item ___ items (Type one word)",
     [], ["in"], "p23 item in items"),
    ("tf", "v-for is used to traverse over an object and display the required data.",
     ["True", "False"], ["A"], "p22 定义句"),

    # ---- Transition & Animation (p26-36) ----
    ("single", "Which Vue element is used as a wrapper to apply transition effects?",
     ["<transition>", "<animation>", "<effect>", "<animate>"], ["A"], "p27 语法"),
    ("single", "Which transition class is called initially before the element is updated or added (the starting state)?",
     ["v-enter-active", "v-enter", "v-leave", "v-leave-active"], ["B"], "p29 v-enter 定义"),
    ("single", "Which transition class defines the delay, duration, and easing curve for the entering phase?",
     ["v-enter", "v-leave", "v-enter-active", "v-leave-active"], ["C"], "p29 v-enter-active 定义"),
    ("single", "Which transition class is applied during the leaving phase and removed when the transition is done?",
     ["v-enter", "v-enter-active", "v-leave", "v-leave-active"], ["D"], "p29 v-leave-active 定义"),
    ("multi", "Which of the following are transition classes in Vue? (Select all that apply)",
     ["v-enter", "v-enter-active", "v-leave", "v-leave-active", "v-bind"], ["A", "B", "C", "D"], "p29 类列表"),
    ("single", "If a transition is named 'fade', what does the entering class become?",
     ["v-enter", "fade-enter", "enter-fade", "fade-enter-active"], ["B"], "p29 前缀规则"),
    ("single", "Which third-party CSS animation library is mentioned as integrable with Vue transitions?",
     ["Bootstrap", "Animate.css", "Velocity.js", "jQuery UI"], ["B"], "p27/p36 Animate.css"),
    ("single", "Which third-party JavaScript animation library is mentioned as integrable?",
     ["Animate.css", "Velocity.js", "jQuery", "React"], ["B"], "p27 Velocity.js"),
    ("multi", "Which attributes can be added to the transition element to specify custom transition classes? (Select all that apply)",
     ["enter-class", "enter-active-class", "leave-active-class", "data-class"], ["A", "B", "C"], "p34 自定义类属性"),
    ("single", "Custom transition classes are generally used when working with an external CSS library such as ____.",
     ["Animate.css", "Bootstrap", "Normalize.css", "Foundation"], ["A"], "p34 用途"),
    ("blank", "In the fade transition example, how many seconds does the opacity transition take? (Type a number)",
     [], ["3"], "p28 transition: opacity 3s"),
    ("tf", "Animation classes in Vue are applied in the same way as transition classes.",
     ["True", "False"], ["A"], "p31 定义句"),
    ("single", "In the animation example, what does @keyframes shift-in rotate the image from and to?",
     ["0 to 180 degrees", "0 to 360 degrees", "90 to 360 degrees", "0 to 90 degrees"], ["B"], "p31-33 keyframes"),
]

STOP = set("a an the of to in on for is are be with and or which what does do how can when this that it its from by as at you your we".split())


def norm(t):
    t = re.sub(r"[^a-z0-9 ]+", " ", (t or "").lower())
    return " ".join(w for w in t.split() if w not in STOP)


def tokens(t):
    return set(norm(t).split())


def existing_stems():
    stems = set()
    # raw 真题
    raw = json.load(open(RAW, encoding="utf-8"))
    for qs in raw.values():
        for q in qs:
            if q.get("title"):
                stems.add(norm(q["title"]))
    # 已有预测题 + 教师题（Web）
    for fn in (PRED, TEACHER):
        data = json.load(open(fn, encoding="utf-8"))
        for s in data["subjects"]:
            for q in s["questions"]:
                stems.add(norm(q["t"]))
    return stems


def main():
    data = json.load(open(PRED, encoding="utf-8"))
    web = [s for s in data["subjects"] if s["key"] == "Web"][0]
    stems = existing_stems()
    added, skipped = [], []
    for ty, t, o, a, why in Q:
        n = norm(t)
        if n in stems:
            skipped.append(t)
            continue
        # Jaccard 防近似重复
        toks = tokens(t)
        dup = False
        for s in stems:
            st = set(s.split())
            if not toks or not st:
                continue
            j = len(toks & st) / len(toks | st)
            if j >= 0.85:
                dup = True
                break
        if dup:
            skipped.append(t)
            continue
        web["questions"].append({"ty": ty, "t": t, "o": o, "a": a, "src": SRC, "why": why})
        stems.add(n)
        added.append(t)
    if "count" in web:
        web["count"] = len(web["questions"])
    with open(PRED, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(json.dumps({"added": len(added), "skipped": len(skipped),
                      "web_total": len(web["questions"])}, ensure_ascii=False, indent=2))
    for t in skipped:
        print("SKIP(dup):", t[:90])


if __name__ == "__main__":
    main()
