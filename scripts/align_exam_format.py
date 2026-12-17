#!/usr/bin/env python3
"""按试卷题型图改造 predicted-questions.json：
   - 移除多选题（考试无此题型）
   - 新增 match 配对题（Java/Web）
   - 新增 Java descriptive 描述题 + essay 论述题
   - Web 现有 essay 标记 sub=long（长答题）
   可重复运行（幂等：先移除本脚本生成的目标题再重写）。
"""
import json
import os

BASE = "/Users/delinger/Desktop/2026 考试/niit/question-bank"
PRED = os.path.join(BASE, "predicted-questions.json")
TEACHER = os.path.join(BASE, "teacher-questions.json")
GENERATED_SRC = "试卷题型对齐"

L = "ABCDEFGH"


def mk_match(t, Ls, Rs, ans, why, src="试卷题型对齐 · Match"):
    return {"ty": "match", "t": t, "L": Ls, "R": Rs, "a": list(ans), "src": src, "why": why}


def mk_essay(t, answer, sub, why, src="试卷题型对齐 · Essay"):
    return {"ty": "essay", "t": t, "o": [], "a": [answer], "sub": sub, "src": src, "why": why}


# ---------------- Java 配对题 ----------------
JAVA_MATCH = [
    mk_match("Match each Java keyword with its purpose.",
        ["class", "static", "final", "this"],
        ["Refers to the current object", "Declares a blueprint for objects", "Belongs to the class, not an instance", "Cannot be changed or re-assigned"],
        ["B", "C", "D", "A"], "Keyword 含义配对"),
    mk_match("Match each collection type with its key characteristic.",
        ["ArrayList", "HashMap", "LinkedList", "HashSet"],
        ["Stores key-value pairs", "Ordered, index-based, resizable array", "No duplicate elements", "Doubly-linked list, fast insert/delete"],
        ["B", "A", "D", "C"], "Ch7 集合配对"),
    mk_match("Match each access modifier with its visibility.",
        ["public", "private", "protected", "default"],
        ["Same package only", "Same package and subclasses", "Everywhere", "Same class only"],
        ["C", "D", "B", "A"], "访问修饰符配对"),
    mk_match("Match each exception-handling keyword with its role.",
        ["try", "catch", "finally", "throw"],
        ["Always executes regardless of exception", "Handles a thrown exception", "Creates and throws an exception", "Block of code that may throw"],
        ["A", "B", "D", "C"], "异常处理配对"),
    mk_match("Match each Java tool with its description.",
        ["JDK", "JRE", "JVM", "IDE"],
        ["Runs compiled bytecode", "Development kit including compiler", "Provides libraries to run programs", "Software for writing and debugging code"],
        ["B", "C", "A", "D"], "JDK/JRE/JVM 配对"),
    mk_match("Match each comparison operator/method with its meaning.",
        ["==", "equals()", "compareTo()", "instanceof"],
        ["Compares object content", "Checks reference equality", "Tests object type", "Returns negative/zero/positive"],
        ["B", "A", "D", "C"], "比较运算配对"),
    mk_match("Match each loop/statement with its behavior.",
        ["for", "while", "do-while", "switch"],
        ["Executes at least once", "Pre-test loop", "Selects among cases", "Counter-controlled loop"],
        ["D", "B", "A", "C"], "循环语句配对"),
    mk_match("Match each primitive type with its category.",
        ["int", "double", "boolean", "char"],
        ["Single 16-bit Unicode character", "True or false value", "32-bit integer", "64-bit floating point"],
        ["C", "D", "B", "A"], "基本类型配对"),
    mk_match("Match each String-related class with its trait.",
        ["String", "StringBuilder", "StringBuffer", "char"],
        ["Mutable and synchronized", "Primitive character type", "Immutable object", "Mutable and not synchronized"],
        ["C", "D", "A", "B"], "字符串类配对"),
    mk_match("Match each OOP keyword with its meaning.",
        ["extends", "implements", "interface", "abstract"],
        ["A contract of methods", "Cannot be instantiated", "Inherit from a class", "Implement an interface"],
        ["C", "D", "A", "B"], "OOP 关键字配对"),
    mk_match("Match each Stream operation with its function.",
        ["filter()", "map()", "collect()", "forEach()"],
        ["Transforms each element", "Accumulates into a result", "Keeps elements matching a predicate", "Performs an action per element"],
        ["C", "A", "B", "D"], "Stream 操作配对"),
    mk_match("Match each Optional method with its behavior.",
        ["of()", "ofNullable()", "orElse()", "ifPresent()"],
        ["Returns value or default", "Requires non-null value", "Accepts null safely", "Runs action if value present"],
        ["B", "C", "A", "D"], "Optional 方法配对"),
    mk_match("Match each module-info directive with its role.",
        ["requires", "exports", "opens", "uses"],
        ["Makes a package public to other modules", "Declares a module dependency", "Declares a service to consume", "Allows reflective access"],
        ["B", "A", "D", "C"], "模块系统配对"),
    mk_match("Match each number wrapper with its primitive.",
        ["Integer", "Double", "Boolean", "Character"],
        ["double", "boolean", "int", "char"],
        ["C", "A", "B", "D"], "包装类配对"),
    mk_match("Match each exception class with its situation.",
        ["NullPointerException", "ArrayIndexOutOfBoundsException", "ClassCastException", "ArithmeticException"],
        ["Invalid array index", "Divide by zero", "Accessing null object", "Incompatible type cast"],
        ["C", "A", "D", "B"], "异常类配对"),
    mk_match("Match each method concept with its definition.",
        ["constructor", "overloading", "overriding", "encapsulation"],
        ["Same name, different parameters", "Hides internal details", "Redefines a parent method", "Initializes a new object"],
        ["D", "A", "C", "B"], "方法概念配对"),
    mk_match("Match each String method with its result.",
        ["startsWith()", "length()", "substring()", "charAt()"],
        ["Number of characters", "Character at an index", "Tests prefix", "Part of the string"],
        ["C", "A", "D", "B"], "String 方法配对"),
    mk_match("Match each Java concept with its description.",
        ["record", "sealed class", "var", "interface static method"],
        ["Type inference for local variables", "Restricts which classes may extend it", "Helper method with a body in an interface", "Immutable transparent carrier class"],
        ["D", "B", "A", "C"], "现代 Java 特性配对"),
]

# ---------------- Web 配对题 ----------------
WEB_MATCH = [
    mk_match("Match each HTML table tag with its purpose.",
        ["<table>", "<tr>", "<td>", "<th>"],
        ["Defines a table row", "Header cell", "Defines a table", "Standard data cell"],
        ["C", "A", "D", "B"], "Ch3 表格标签配对"),
    mk_match("Match each HTML tag with its purpose.",
        ["<img>", "<a>", "<form>", "<br>"],
        ["Defines a hyperlink", "Inserts a line break", "Embeds an image", "Collects user input"],
        ["C", "A", "D", "B"], "基础标签配对"),
    mk_match("Match each CSS property with its effect.",
        ["color", "text-align", "background", "float"],
        ["Sets horizontal text alignment", "Sets text color", "Places element left/right", "Sets background color or image"],
        ["B", "A", "D", "C"], "CSS 属性配对"),
    mk_match("Match each Vue directive with its purpose.",
        ["v-if", "v-for", "v-bind", "v-on"],
        ["Render a list of items", "Listen to DOM events", "Conditionally render a block", "Bind an HTML attribute"],
        ["C", "A", "D", "B"], "Vue 指令配对"),
    mk_match("Match each Vue event modifier with its effect.",
        [".once", ".prevent", ".stop", ".capture"],
        ["Call stopPropagation()", "Use capture mode", "Run only once", "Call preventDefault()"],
        ["C", "D", "A", "B"], "Vue Part2 事件修饰符配对"),
    mk_match("Match each Vue key modifier with the key it detects.",
        [".enter", ".tab", ".delete", ".esc"],
        ["Tab key", "Escape key", "Enter key", "Delete and Backspace"],
        ["C", "A", "D", "B"], "Vue Part2 按键修饰符配对"),
    mk_match("Match each HTML document tag with its role.",
        ["<head>", "<body>", "<title>", "<meta>"],
        ["Visible page content", "Page title in browser tab", "Metadata such as charset", "Container for head elements"],
        ["A", "B", "D", "C"], "文档结构配对"),
    mk_match("Match each list tag with its meaning.",
        ["<ul>", "<ol>", "<li>", "<dl>"],
        ["Definition list", "Ordered list", "Unordered list", "List item"],
        ["C", "B", "D", "A"], "列表标签配对"),
    mk_match("Match each jQuery effect with its action.",
        ["hide()", "show()", "toggle()", "fadeIn()"],
        ["Reveals matched elements", "Switches visibility", "Hides matched elements", "Fades in with opacity"],
        ["C", "A", "B", "D"], "jQuery 特效配对"),
    mk_match("Match each DOM method with what it returns.",
        ["getElementById()", "querySelector()", "getElementsByClassName()", "querySelectorAll()"],
        ["First element matching a CSS selector", "A live HTMLCollection", "A static NodeList", "The element with the given id"],
        ["D", "A", "B", "C"], "DOM 方法配对"),
    mk_match("Match each form attribute with its role.",
        ["action", "method", "novalidate", "required"],
        ["Skips validation on submit", "Sends form data via get/post", "Field must be filled", "URL that receives the form"],
        ["D", "B", "A", "C"], "表单属性配对"),
    mk_match("Match each CSS box-model part with its meaning.",
        ["margin", "padding", "border", "content"],
        ["Space inside the border", "The actual element text/image", "Space outside the border", "Line around the padding"],
        ["C", "A", "D", "B"], "盒模型配对"),
    mk_match("Match each CSS selector with what it selects.",
        ["#main", ".box", "p", "div > p"],
        ["All <p> elements", "Element with id main", "A <p> that is a direct child of div", "All elements with class box"],
        ["B", "D", "A", "C"], "CSS 选择器配对"),
    mk_match("Match each JavaScript keyword with its use.",
        ["var", "let", "const", "function"],
        ["Block-scoped, reassignable", "Declares a function", "Function-scoped variable", "Block-scoped, cannot be reassigned"],
        ["C", "A", "D", "B"], "JS 变量声明配对"),
    mk_match("Match each Vue transition class with when it applies.",
        ["v-enter", "v-enter-active", "v-leave", "v-leave-active"],
        ["Applied during the whole entering phase", "Starting state before insertion", "Applied during the whole leaving phase", "Added when leaving is triggered"],
        ["B", "A", "D", "C"], "Vue Part2 过渡类配对"),
    mk_match("Match each HTML input type with its purpose.",
        ["text", "radio", "checkbox", "submit"],
        ["Single-line text", "Button that submits the form", "Pick one from a group", "Toggle on/off"],
        ["A", "C", "D", "B"], "input 类型配对"),
    mk_match("Match each CSS table property with its effect.",
        ["border-collapse", "caption-side", "colspan", "rowspan"],
        ["Merges adjacent borders", "Number of columns a cell spans", "Position of the table caption", "Number of rows a cell spans"],
        ["A", "C", "B", "D"], "CSS 表格属性配对"),
    mk_match("Match each web technology with its role.",
        ["HTML", "CSS", "JavaScript", "jQuery"],
        ["Adds behavior and interactivity", "Structure of the page", "Simplifies DOM scripting", "Presentation and styling"],
        ["B", "D", "A", "C"], "Web 技术配对"),
]

# ---------------- Java 描述题（2分，简短） ----------------
JAVA_DESC = [
    ("What is a constructor in Java? State two of its rules.",
     "A constructor is a special method used to initialize a newly created object. Rules: it must have the same name as the class, and it has no return type. A default no-arg constructor is provided if none is declared.", "构造器定义与规则"),
    ("Describe the difference between JDK, JRE and JVM.",
     "JDK is the development kit containing the compiler and tools. JRE provides the libraries needed to run Java programs. JVM is the virtual machine that executes compiled bytecode.", "JDK/JRE/JVM 区别"),
    ("What is the difference between == and equals() in Java?",
     "== compares references (memory addresses) for objects, or values for primitives. equals() is a method that compares object content when overridden (e.g. String).", "== vs equals"),
    ("What is encapsulation and how is it achieved in Java?",
     "Encapsulation hides internal data and exposes controlled access. It is achieved by declaring fields private and providing public getter/setter methods.", "封装概念"),
    ("Explain method overloading with an example.",
     "Overloading means multiple methods with the same name but different parameter lists in one class. Example: add(int,int) and add(double,double). The compiler chooses based on arguments.", "方法重载"),
    ("What are checked and unchecked exceptions?",
     "Checked exceptions are verified at compile time and must be caught or declared (e.g. IOException). Unchecked exceptions occur at runtime and inherit RuntimeException (e.g. NullPointerException).", "受检/非受检异常"),
    ("Describe the main difference between ArrayList and LinkedList.",
     "ArrayList stores elements in a resizable array, giving fast random access by index. LinkedList stores nodes, giving faster insertion and deletion but slower indexed access.", "ArrayList vs LinkedList"),
    ("What is the purpose of the static keyword?",
     "static members belong to the class rather than any instance. A static method or field is shared by all objects and can be called using the class name.", "static 关键字"),
    ("What does the final keyword do when applied to a variable, method and class?",
     "A final variable cannot be reassigned. A final method cannot be overridden. A final class cannot be extended.", "final 关键字"),
    ("Explain the difference between an interface and an abstract class.",
     "An interface defines a contract of abstract methods (a class can implement many). An abstract class can have both abstract and concrete methods (a class extends only one).", "接口 vs 抽象类"),
    ("What is autoboxing and unboxing?",
     "Autoboxing converts a primitive to its wrapper class automatically (int to Integer). Unboxing converts a wrapper back to its primitive (Integer to int).", "装箱/拆箱"),
    ("Describe the try-catch-finally structure.",
     "try holds code that may throw. catch handles a specific exception. finally always executes whether or not an exception occurred, and is used for cleanup.", "try-catch-finally"),
]

# ---------------- Java 论述题（5分，详细） ----------------
JAVA_ESSAY = [
    ("Explain the four pillars of Object-Oriented Programming with an example of each.",
     "The four pillars are:\n1. Encapsulation - hiding data using private fields with public getters/setters.\n2. Inheritance - a child class reuses fields and methods of a parent via extends.\n3. Polymorphism - one interface, many forms; method overriding and overloading.\n4. Abstraction - exposing essential features while hiding implementation using abstract classes and interfaces.\nEach reduces complexity and improves maintainability of code.", "OOP 四大特性"),
    ("Discuss exception handling in Java. Explain try, catch, finally, throw and throws with an example.",
     "Exception handling manages runtime errors so the program can continue. try encloses risky code. catch handles a matching exception type. finally always runs for cleanup such as closing resources. throw creates and throws an exception explicitly. throws declares that a method may pass an exception to its caller. Example: a divide method that throws ArithmeticException when the divisor is zero; the caller catches it in catch and always prints a message in finally.", "异常处理论述"),
    ("Compare ArrayList, LinkedList and HashMap. When would you use each?",
     "ArrayList is an index-based resizable array with fast random access; use it when you read by index often. LinkedList is a doubly-linked list with fast insertion/deletion; use it when you modify the list frequently. HashMap stores key-value pairs with no guaranteed order; use it when you need fast lookup by key. All three implement interfaces from the Java Collections Framework and are not synchronized.", "集合框架论述"),
    ("Explain generics in Java and the benefit of type safety. Include type erasure.",
     "Generics allow a class or method to operate on a type parameter, e.g. List<String>. They provide compile-time type checking, removing the need for casts and preventing ClassCastException at runtime. Type erasure means the compiler removes generic type information so the bytecode contains raw types, ensuring backward compatibility. For example, List<String> and List<Integer> both become List at runtime.", "泛型与类型擦除"),
    ("Describe the Java memory model in terms of stack, heap and garbage collection.",
     "Local variables and method calls live on the stack, which is per-thread. Objects and instance fields live on the heap, shared by all threads. The garbage collector automatically reclaims heap memory occupied by objects that are no longer reachable, preventing memory leaks. Understanding this separation explains why primitives are copied by value and why reference variables point to heap objects.", "内存模型论述"),
    ("Explain the Stream API with filter, map and collect. Give a short pipeline example.",
     "A Stream is a sequence of elements supporting functional-style operations. filter() keeps elements matching a predicate. map() transforms each element. collect() accumulates results into a container. Example: list.stream().filter(x -> x > 10).map(x -> x * 2).collect(Collectors.toList()) doubles all elements greater than ten. Streams do not modify the source and support lazy evaluation.", "Stream API 论述"),
    ("What are access modifiers in Java? Compare public, protected, default and private.",
     "Java has four access levels. public is accessible from anywhere. protected is accessible in the same package and in subclasses even in other packages. default (package-private) is only accessible within the same package. private is accessible only inside the declaring class. Choosing the narrowest modifier that works is a key encapsulation practice.", "访问修饰符论述"),
    ("Explain inheritance and polymorphism with a real-world example.",
     "Inheritance lets a subclass acquire fields and methods of a superclass using extends. For example, Dog extends Animal and inherits eat(). Polymorphism allows a reference of type Animal to point to a Dog object, and calling speak() invokes Dog's overridden version. This enables code to work with the general type while behaving correctly for each specific subtype, improving extensibility.", "继承与多态论述"),
    ("Describe records, sealed classes and pattern matching in modern Java.",
     "A record is an immutable transparent carrier declared with record Point(int x, int y); the compiler generates the constructor, getters, equals, hashCode and toString. A sealed class restricts which subclasses may extend it using permits, giving controlled hierarchies. Pattern matching for instanceof lets you write if (obj instanceof String s) and use s directly, reducing boilerplate casts. Together they make Java code more concise and safer.", "现代 Java 特性论述"),
    ("Explain the difference between an Error and an Exception and describe common exception classes.",
     "An Error indicates a serious system problem that applications should not try to catch, such as OutOfMemoryError. An Exception represents a recoverable condition. Checked exceptions like IOException must be handled at compile time, while runtime exceptions like NullPointerException, ArrayIndexOutOfBoundsException and ClassCastException indicate programming mistakes. Proper handling uses try-catch-finally and avoids catching Error.", "Error vs Exception 论述"),
]


def main():
    data = json.load(open(PRED, encoding="utf-8"))
    web_teacher = json.load(open(TEACHER, encoding="utf-8"))

    for s in data["subjects"]:
        key = s["key"]
        qs = s["questions"]
        # 1) 移除多选题 + 移除本脚本上次生成的题（幂等）
        qs = [q for q in qs if q.get("ty") != "multi" and q.get("src") != GENERATED_SRC]
        if key == "Java":
            qs += JAVA_MATCH + [mk_essay(t, a, "descriptive", why, GENERATED_SRC + " · Descriptive")
                                for t, a, why in JAVA_DESC]
            qs += [mk_essay(t, a, "essay", why, GENERATED_SRC + " · Essay")
                   for t, a, why in JAVA_ESSAY]
        else:
            qs += WEB_MATCH
        s["questions"] = qs
        s["count"] = len(qs)

    # Web 教师题里的 essay 标记为 long（长答题）
    for s in web_teacher["subjects"]:
        if s["key"] == "Web":
            for q in s["questions"]:
                if q.get("ty") == "essay" and not q.get("sub"):
                    q["sub"] = "long"
    with open(TEACHER, "w", encoding="utf-8") as f:
        json.dump(web_teacher, f, ensure_ascii=False, indent=2)

    with open(PRED, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    for s in data["subjects"]:
        from collections import Counter
        c = Counter(q["ty"] for q in s["questions"])
        sub = Counter(q.get("sub", "-") for q in s["questions"] if q["ty"] == "essay")
        print(s["key"], "total", len(s["questions"]), dict(c), "essay-sub", dict(sub))


if __name__ == "__main__":
    main()
