#!/usr/bin/env python3
"""把两份 Java 教师复习 PDF 并入 teacher-questions.json（Java 教师题库）。

来源文件（java/ 下）：
  - Java Review - Fill in the blanks - for Final Exam.pdf （64 题，含官方答案）
  - Java Review Questions - True or False.pdf （49 题，含官方答案）

可重复运行：按归一化题干去重（完全同题或新题干被已有题干包含时跳过）。
多空填空题用 nb 字段记录空位数，a 为按空位顺序排列的答案（每个答案元素内可用
" or " / "|" 分隔可接受写法）；单空填空题 a 为可接受的答案列表（沿用旧格式）。
"""
import html
import json
import os
import re

BASE = "/Users/delinger/Desktop/2026 考试/niit/question-bank"
TEACHER = os.path.join(BASE, "teacher-questions.json")
PRED = os.path.join(BASE, "predicted-questions.json")
RAW = os.path.join(BASE, "raw-questions-2026-12-16.json")

WHY = "教师复习 PDF 原题（带官方答案）"

# (ty, 题干, 选项, 答案, nb)  nb=0 表示非多空题；多空题答案元素为列表（按空位顺序）
Q = [('tf', 'The JIT compiler converts frequently executed bytecode into native machine code during program execution.', ['True', 'False'], ['A'], 0),
 ('tf', 'Java is case-insensitive language.', ['True', 'False'], ['B'], 0),
 ('tf', 'A constant is a value that should not change after it is assigned.', ['True', 'False'], ['A'], 0),
 ('tf', 'Primitive types in Java are not objects.', ['True', 'False'], ['A'], 0),
 ('tf', 'Unboxing is the automatic conversion of a wrapper object back into its primitive value.', ['True', 'False'], ['A'], 0),
 ('tf', 'The Scanner class cannot be used to read input from the keyboard.', ['True', 'False'], ['B'], 0),
 ('tf', 'Casting is required when a value is converted from a narrower type to a wider type.', ['True', 'False'], ['B'], 0),
 ('tf', 'Control flow decides which statements should be executed and which statements should be skipped.', ['True', 'False'], ['A'], 0),
 ('tf', 'The switch statement is useful when a program must choose one action from several fixed options.', ['True', 'False'], ['A'], 0),
 ('tf', 'A switch statement commonly uses break to stop execution after a matching case is completed.', ['True', 'False'], ['A'], 0),
 ('tf', 'A switch expression is a modern form of switch that can produce a value.', ['True', 'False'], ['A'], 0),
 ('tf', 'Switch expressions are useful when a program must choose and assign a result based on a fixed set of values.', ['True', 'False'], ['A'], 0),
 ('tf', 'A for loop is suitable when the number of repetitions is unknown.', ['True', 'False'], ['B'], 0),
 ('tf', 'A while loop is suitable when repetition depends on a condition checked before each execution.', ['True', 'False'], ['A'], 0),
 ('tf', 'A do...while loop executes the loop body at least once and then checks the condition.', ['True', 'False'], ['A'], 0),
 ('tf', 'A nested loop is a loop written outside another loop.', ['True', 'False'], ['B'], 0),
 ('tf', 'Array traversal means visiting each element in an array.', ['True', 'False'], ['A'], 0),
 ('tf', 'A wrapper class represents a primitive value as an object.', ['True', 'False'], ['A'], 0),
 ('tf', 'A class defines the structure from which objects are created.', ['True', 'False'], ['A'], 0),
 ('tf', 'A default constructor does receive arguments.', ['True', 'False'], ['B'], 0),
 ('tf', "The 'this' keyword refers to the current object.", ['True', 'False'], ['A'], 0),
 ('tf', 'Method overloading means defining multiple methods with the same name but different parameter lists in the same class.', ['True', 'False'], ['A'], 0),
 ('tf', 'Method overriding means redefining a superclass method in a subclass with the same method signature.', ['True', 'False'], ['A'], 0),
 ('tf', 'An abstract class can contain fields, constructors, concrete methods, and abstract methods.', ['True', 'False'], ['A'], 0),
 ('tf', 'An abstract method has no body and must be implemented by a concrete subclass.', ['True', 'False'], ['A'], 0),
 ('tf', 'An abstract class can be instantiated directly.', ['True', 'False'], ['B'], 0),
 ('tf', 'Enums are useful when a value must be selected from a known list.', ['True', 'False'], ['A'], 0),
 ('tf', 'A DTO (Data Transfer Object) carries data between different layers or components of an application.', ['True', 'False'], ['A'], 0),
 ('tf', 'A non-sealed subclass does not allow other classes to extend it.', ['True', 'False'], ['B'], 0),
 ('tf', 'Pattern matching for switch allows a switch expression or statement to select behavior based on the runtime type of a value.', ['True', 'False'], ['A'], 0),
 ('tf', 'Casting should be used carefully because an unsafe object cast can cause a ClassCastException at runtime.', ['True', 'False'], ['A'], 0),
 ('tf', 'Local classes are declared inside a method.', ['True', 'False'], ['A'], 0),
 ('tf', 'Checked exceptions are not verified by the compiler.', ['True', 'False'], ['B'], 0),
 ('tf', 'The try block contains code that may cause an exception.', ['True', 'False'], ['A'], 0),
 ('tf', 'The catch block handles a generic exception type.', ['True', 'False'], ['B'], 0),
 ('tf', 'The throws keyword is used in a method declaration to indicate that the method may propagate an exception to its caller.', ['True', 'False'], ['A'], 0),
 ('tf', 'A try-with-resources statement automatically closes resources that implement AutoCloseable.', ['True', 'False'], ['A'], 0),
 ('tf', 'Optional is a container object that may contain a value or be empty.', ['True', 'False'], ['A'], 0),
 ('tf', 'A simple test case normally follows three parts: arrange, act, and assert.', ['True', 'False'], ['A'], 0),
 ('tf', 'In collection framework, Queue stores elements waiting to be processed.', ['True', 'False'], ['A'], 0),
 ('tf', 'An Iterator gives more control and can be useful when elements need to be removed safely during traversal.', ['True', 'False'], ['A'], 0),
 ('tf', 'Generics allow classes, interfaces, and methods to work with a specific type while still keeping the design reusable.', ['True', 'False'], ['A'], 0),
 ('tf', 'Functional interfaces cannot be implemented using a lambda expression.', ['True', 'False'], ['B'], 0),
 ('tf', 'Lambdas are commonly used with collection processing and streams because they make conditions, transformations, and actions direct.', ['True', 'False'], ['A'], 0),
 ('tf', 'A stream is created from a source such as a collection.', ['True', 'False'], ['A'], 0),
 ('tf',
  'A file operation may fail because the file does not exist, the folder is not available, permissions are missing, or the data format is not suitable for processing.',
  ['True', 'False'],
  ['A'],
  0),
 ('tf', 'A byte stream reads one or more bytes.', ['True', 'False'], ['A'], 0),
 ('tf', 'A Path represents the location of a file or folder.', ['True', 'False'], ['A'], 0),
 ('tf', 'Files contains static methods for reading, writing, checking, creating, copying, moving, and deleting files.', ['True', 'False'], ['A'], 0),
 ('blank', 'A ________ defines the structure and behavior of an entity, while an ________ represents a real instance of that class.', [], ['class', 'object'], 2),
 ('blank', 'Java programs are compiled into an intermediate form known as ________.', [], ['bytecode'], 0),
 ('blank', 'A Java program is written in a ________ source file and compiled into a ________ file containing bytecode.', [], ['.java', '.class'], 2),
 ('blank', 'To improve performance, the JVM uses a ________ compiler.', [], ['Just-In-Time'], 0),
 ('blank', '________ stores objects created during program execution.', [], ['Heap Memory'], 0),
 ('blank', 'A reserved word with a predefined language meaning is called ________.', [], ['keywords', 'keyword'], 0),
 ('blank', 'A ________ is a named memory location that stores a value.', [], ['variable'], 0),
 ('blank', 'Java uses the ________ keyword to create constants.', [], ['final'], 0),
 ('blank', '________ are object-based versions of primitive types.', [], ['Wrapper classes', 'Wrapper class'], 0),
 ('blank', '________ is the automatic conversion of a primitive value into its corresponding wrapper object.', [], ['Autoboxing'], 0),
 ('blank', '________ decides the order in which operators are evaluated in an expression.', [], ['Operator precedence'], 0),
 ('blank', '________ is a fixed-size group of values of the same data type.', [], ['Array'], 0),
 ('blank', '________ sorts values in ascending order.', [], ['Arrays.sort(array)', 'Arrays.sort()', 'Arrays.sort'], 0),
 ('blank', 'A ________ object represents a sequence of characters and its values are immutable.', [], ['String'], 0),
 ('blank',
  '________ stores a date without time, ________ stores time without date, and ________ stores both date and time.',
  [],
  ['LocalDate or Local Date', 'LocalTime or Local Time', 'LocalDateTime or Local Date Time'],
  3),
 ('blank', '________ are patterns used to check whether text follows a required structure', [], ['Regular expressions', 'Regular expression'], 0),
 ('blank', 'An ________ is an actual instance created from a class.', [], ['object'], 0),
 ('blank', '________ hold object data, while ________ perform operations using that data.', [], ['Fields or field', 'methods or method'], 2),
 ('blank', 'The ________ creates an object in memory and returns a reference to that object.', [], ['new operator', 'new'], 0),
 ('blank', '________ means defining more than one constructor in the same class with different parameter lists.', [], ['Constructor overloading'], 0),
 ('blank', '________ control where a class, field, constructor, or method can be accessed.', [], ['Access modifiers', 'Access modifier'], 0),
 ('blank', '________ allows one class to reuse fields and methods from another class.', [], ['Inheritance'], 0),
 ('blank', '________ means one reference type can point to different object types, and the method that runs depends on the actual object.', [], ['Polymorphism'], 0),
 ('blank', 'An ________ defines behavior that a class agrees to implement', [], ['interface'], 0),
 ('blank', 'An ________ is a special Java type used to define a fixed set of named constants.', [], ['enum'], 0),
 ('blank', 'A ________ is a compact Java type designed to model immutable data.', [], ['record'], 0),
 ('blank', 'A ________ restricts which classes can extend it.', [], ['sealed class', 'sealed classes'], 0),
 ('blank', 'A ________ must declare whether it is final, sealed, or non-sealed.', [], ['permitted subclass', 'permitted subclasses'], 0),
 ('blank', 'Pattern matching for ________ checks whether an object is of a certain type and, when the check succeeds, creates a variable of that type.', [], ['instanceof'], 0),
 ('blank', 'A ________ allows code to match a record and extract its component values in the same operation.', [], ['record pattern', 'record patterns'], 0),
 ('blank', '________ works with reference types and is commonly used in inheritance hierarchies.', [], ['Object casting', 'casting'], 0),
 ('blank', '________ is declared inside another class and is not static.', [], ['Regular inner class'], 0),
 ('blank', 'An ________ is a serious problem usually outside normal application control.', [], ['error'], 0),
 ('blank', 'An ________ is a condition that occurs during program execution and can be handled by application code.', [], ['exception'], 0),
 ('blank', '________ are usually caused by programming mistakes or invalid runtime conditions and are not forced by the compiler.', [], ['Unchecked exceptions', 'Unchecked exception'], 0),
 ('blank', 'The ________ contains clean-up code that should run whether an exception occurs or not.', [], ['finally block'], 0),
 ('blank', 'The ________ keyword is used to throw an exception object from within a method.', [], ['throw'], 0),
 ('blank', 'A ________ is a user-defined exception class.', [], ['custom exception', 'user-defined exception'], 0),
 ('blank', 'A ________ verifies a small unit of program behavior, typically a single method or class.', [], ['unit test', 'unittest'], 0),
 ('blank', 'The ________ is a set of interfaces and classes used to store and process groups of objects.', [], ['Java Collection Framework', 'Collection Framework'], 0),
 ('blank', 'The ________ is the root interface for many collection types such as List, Set, and Queue.', [], ['Collection interface'], 0),
 ('blank', 'A ________ stores elements in insertion order and allows duplicate values.', [], ['List'], 0),
 ('blank', '________ is commonly used when fast random (indexed) access is required.', [], ['ArrayList'], 0),
 ('blank', '________ stores unique values and does not guarantee iteration order.', [], ['HashSet'], 0),
 ('blank', '________ stores unique values in sorted order.', [], ['TreeSet'], 0),
 ('blank', '________ provides efficient key-based lookup and does not guarantee key ordering.', [], ['HashMap'], 0),
 ('blank', '________ stores key-value pairs sorted according to the natural ordering of keys (or a supplied Comparator).', [], ['TreeMap'], 0),
 ('blank', 'Collections can be traversed using a ________ when every element needs to be read.', [], ['for-each loop', 'enhanced for loop'], 0),
 ('blank', '________ is a class that works with a type parameter.', [], ['Generic class', 'generic classes'], 0),
 ('blank', 'In the context of generics, ________ limits the unknown type to a range of types.', [], ['Bounded wildcard', 'Bounded wildcards'], 0),
 ('blank', 'A ________ is an interface that has exactly one abstract method.', [], ['functional interface'], 0),
 ('blank', 'A ________ provides a short way to write behavior for a functional interface.', [], ['lambda expression'], 0),
 ('blank', 'The ________ processes data as a sequence of operations.', [], ['Stream API'], 0),
 ('blank', '________ such as filter(), map(), and sorted() describe processing steps.', [], ['Intermediate operations', 'Intermediate operation'], 0),
 ('blank', '________ such as collect(), toList(), forEach(), and reduce() produce the final result or action.', [], ['Terminal operations', 'Terminal operation'], 0),
 ('blank', '________ is the process of storing data in files and retrieving data from files when required.', [], ['File handling', 'file handling or file I/O'], 0),
 ('blank', '________ will add new data without removing existing content.', [], ['Append file', 'append mode'], 0),
 ('blank', '________ will verify whether a path or file is available.', [], ['Check file', 'exists check'], 0),
 ('blank', '________ and ________ improve text processing by reading and writing larger blocks internally.', [], ['BufferedReader or Buffered Reader', 'BufferedWriter or Buffered Writer'], 2),
 ('blank', 'The NIO.2 API provides the ________ interface and the ________ utility class for modern file and directory operations.', [], ['Path', 'Files'], 2),
 ('blank', '________ is the process of converting an object into a byte form so that it can be stored or transferred.', [], ['Serialization'], 0),
 ('blank', '________ class writes objects to an output stream.', [], ['ObjectOutputStream'], 0),
 ('blank', 'A ________ is a path of execution inside a program.', [], ['Thread'], 0),
 ('blank', '________ is a task that can be given to a thread.', [], ['Runnable'], 0)]

def norm(t):
    t = html.unescape(t or "")
    return re.sub(r"\s+", " ", t).strip().lower()


def core(t):
    t = norm(t).replace("_", " ")
    return re.sub(r"[^a-z0-9 ]", "", t).strip()


def existing_stems():
    stems = []
    raw = json.load(open(RAW, encoding="utf-8"))
    for qs in raw.values():
        for q in qs:
            if q.get("title"):
                stems.append((norm(q["title"]), core(q["title"])))
    for fn in (PRED, TEACHER):
        data = json.load(open(fn, encoding="utf-8"))
        for s in data["subjects"]:
            for q in s["questions"]:
                stems.append((norm(q["t"]), core(q["t"])))
    return stems


def main():
    data = json.load(open(TEACHER, encoding="utf-8"))
    java = [s for s in data["subjects"] if s["key"] == "Java"][0]
    ex = existing_stems()
    exact = {n for n, _ in ex}
    cores = [c for _, c in ex if len(c) >= 40]
    added, skipped = 0, []
    n_tf = n_bl = 0
    for ty, t, o, a, nb in Q:
        n, c = norm(t), core(t)
        dup = n in exact or (ty == "tf" and len(c) >= 40 and any(c in x for x in cores))
        if dup:
            skipped.append(t)
            continue
        item = {"ty": ty, "t": t, "o": list(o), "a": a, "src": "", "why": WHY}
        if ty == "blank":
            n_bl += 1
            item["src"] = "教师复习 PDF · 填空 #%02d" % n_bl
            if nb:
                item["nb"] = nb
        else:
            n_tf += 1
            item["src"] = "教师复习 PDF · 判断 #%02d" % n_tf
        java["questions"].append(item)
        added += 1
        exact.add(n)
    with open(TEACHER, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(json.dumps({"added": added, "skipped": len(skipped), "added_tf": n_tf,
                      "added_blank": n_bl, "java_teacher_total": len(java["questions"])},
                     ensure_ascii=False, indent=2))
    for t in skipped:
        print("SKIP(dup):", t[:100])


if __name__ == "__main__":
    main()
