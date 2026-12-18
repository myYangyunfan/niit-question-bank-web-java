#!/usr/bin/env python3
"""把 java/Object Oriented Programming in Java Question and Answers.pdf 的 16 道主观题
并入 teacher-questions.json（Java 教师题库，ty=essay）。

来源：java/Object Oriented Programming in Java Question and Answers.pdf（6 页，16 题，带答案）
来源标注：Java OOP Q&A PDF · Q01..Q16
可重复运行：按归一化题干去重（幂等）。
"""
import html
import json
import os
import re

BASE = "/Users/delinger/Desktop/2026 考试/niit/question-bank"
TEACHER = os.path.join(BASE, "teacher-questions.json")

QA = json.loads(r"""[
  {
    "t": "Describe JVM, JRE, JDK and Their Roles.",
    "a": "A Java program is written in a '.java' source file and compiled into a '.class' file containing bytecode. The JVM executes this bytecode on the target system. The JRE provides the JVM and runtime libraries required to run Java applications. The JDK includes the JRE along with development tools such as 'javac', 'java', and 'jshell'. Therefore, a learner or developer should install the JDK, not only the runtime.\n\n| Term | Full Form | Main Purpose | Important Tools / Components | When It Is Used |\n| --- | --- | --- | --- | --- |\n| JVM | Java Virtual Machine | Executes Java bytecode and converts it into instructions that can run on the operating system and hardware. | Class loader, bytecode verifier, execution engine, Just-In-Time compiler | Used whenever a compiled Java program is executed. |\n| JRE | Java Runtime Environment | Provides the environment required to run Java applications. It includes the JVM and standard runtime libraries. | JVM, core libraries, runtime support files | Used when a system needs to run Java programs but does not need to compile or develop them. |\n| JDK | Java Development Kit | Provides the complete set of tools required to develop, compile, test, and run Java programs. | javac, java, jshell, JRE, development tools, standard libraries | Used when writing, compiling, testing, and running Java programs during development. |"
  },
  {
    "t": "Write about basic JVM Memory Areas",
    "a": "While executing a Java program, the JVM uses different memory areas to manage classes, objects, method calls, and temporary values.\n\n- The Method Area stores class-level information such as class names, method details, field details, and other metadata loaded by the JVM. When a class is loaded, its structural information is placed in this area.\n- Heap Memory stores objects created during program execution. For example, when an object is created using the new keyword, memory for that object is allocated in the heap. Heap memory is shared across the application.\n- Stack Memory stores method calls, local variables, and temporary values. Each time a method is called, a new stack frame is created. When the method finishes execution, its stack frame is removed.\n- Garbage Collection is the JVM process that automatically removes unused objects from heap memory. This helps reduce manual memory-management work and improves program reliability."
  },
  {
    "t": "Write about Autoboxing and Unboxing",
    "a": "- Autoboxing is the automatic conversion of a primitive value into its corresponding wrapper object. Ex: Integer x = 10;\n- Unboxing is the automatic conversion of a wrapper object back into its primitive value. Ex: int y = x;\n\nThese conversions help Java work smoothly when primitive values and object-based APIs are used together. Autoboxing and unboxing reduce the amount of conversion code required."
  },
  {
    "t": "Describe the below control statements",
    "a": "Control flow decides which statements should be executed and which statements should be skipped.\n\n1. if and if...else Constructs\nThe if statement is used when a block of code should run only if a condition is true. The if...else construct is used when one block should run if the condition is true and another block should run if the condition is false.\n\n2. the switch Statement\nThe switch statement is useful when a program must choose one action from several fixed options. Instead of writing many if...else if conditions for menu choices, a switch statement can make the code cleaner. A switch statement commonly uses break to stop execution after a matching case is completed. If break is omitted in the traditional switch statement, execution may continue into the next case. This behavior is called fall-through.\n\n3. the switch Expressions\nA switch expression is a modern form of switch that can produce a value. It uses arrow labels and reduces the need for break statements in common cases. Switch expressions are useful when a program must choose and assign a result based on a fixed set of values.\n\n4. for, while and do...while Loops\nA loop is used when a group of statements must be executed repeatedly. A program may process several student records, calculate totals for multiple subjects, allow repeated login attempts, or display a menu until the user chooses to exit.\n- a. A for loop is suitable when the number of repetitions is known.\n- b. A while loop is suitable when repetition depends on a condition checked before each execution.\n- c. A do...while loop executes the loop body at least once and then checks the condition."
  },
  {
    "t": "Write about Manipulating Arrays",
    "a": "An array is useful when the number of values is known and the values belong to the same category. For example, five subject marks can be stored in one int array, and each mark can be accessed using an index. Java array indexes begin at 0, so the first value is stored at index 0 and the last value is stored at length - 1.\n\nCreating one-dimensional arrays\nA one-dimensional array stores values in a single row. It is commonly used for lists such as marks, student IDs, attendance percentages, or fee amounts. The array size is fixed after creation. Therefore, the programmer should decide the required number of elements before creating the array.\n\n```\ndataType[] arrayName = new dataType[size];\narrayName[index] = value;\ndataType value = arrayName[index];\n```\n\nCreating two-dimensional arrays\nA two-dimensional array stores values in rows and columns. It is useful for table-like data. In the EduServe portal, a two-dimensional array can represent marks of multiple students in multiple subjects, attendance values across students and months, or semester-wise fee status. The first index usually represents the row, and the second index represents the column.\n\n```\ndataType[][] arrayName = new dataType[rows][columns];\narrayName[rowIndex][columnIndex] = value;\n```"
  },
  {
    "t": "Write about String, StringBuffer and StringBuilder classes.",
    "a": "Java provides the String class for text values and additional classes such as StringBuilder and StringBuffer for building or modifying text repeatedly.\n\n- String is a class used to store text. A String object represents a sequence of characters. String values are immutable, which means their content cannot be changed after creation. When a method appears to modify a String, Java actually creates a new String value.\n  ```\n  String variableName = \"text value\";\n  int size = variableName.length();\n  ```\n- StringBuffer is mutable and synchronized and is typically used to share text modification in synchronized contexts.\n- When a program repeatedly adds text, using String concatenation many times can create unnecessary temporary objects. StringBuilder provides a mutable sequence of characters and is commonly used when text must be built step by step inside a single thread.\n\nNote: StringBuffer is mutable and synchronized; StringBuilder is also mutable but its methods are not synchronized. For ordinary console programs, StringBuilder is usually sufficient."
  },
  {
    "t": "Describe about Method overloading and overriding",
    "a": "Method overloading means defining multiple methods with the same name but different parameter lists in the same class.\n\nMethod overriding means redefining a superclass method in a subclass with the same method signature.\n\nOverloading supports different input forms, while overriding supports role-specific behavior.\n\n| Feature | Overloading | Overriding |\n| --- | --- | --- |\n| Location | Same class | Subclass redefines superclass method |\n| Parameter list | Must be different | Must be the same |\n| Purpose | Supports multiple input forms | Supports specialized behavior |\n| Example | printReport() and printReport(String type) | StudentUser.displayRole() overrides PortalUser.displayRole() |"
  },
  {
    "t": "Describe Interfaces including default, static and private methods",
    "a": "An interface defines behavior that a class agrees to implement. Default methods provide reusable behavior to implementing classes. Static methods belong to the interface itself. Private methods support reusable logic inside the interface.\n\n| Interface Method Type | Meaning | Example |\n| --- | --- | --- |\n| abstract method | Must be implemented by the implementing class | boolean validate() |\n| default method | Provides reusable behavior to implementing classes | printValidationStatus() |\n| static method | Called using the interface name | Validatable.ruleInformation() |\n| private method | Used only inside the interface | formatMessage() |"
  },
  {
    "t": "Explain Enums and their use cases",
    "a": "An enum is a special Java type used to define a fixed set of named constants. Enums are useful when a value must be selected from a known list.\n\nUsing enums avoids spelling mistakes that can occur with string values. Ex: A program that uses the text value \"Approved\" may also accidentally receive \"approved\", \"APPROVE\", or \"Approved\" misspelled. An enum limits the value to the constants declared inside the enum type.\n\nEnums should be used when a variable is expected to hold one value from a fixed and meaningful set. They make the program easier to read and reduce errors caused by unplanned text values."
  },
  {
    "t": "Explain Sealed classes and its permitted subclasses",
    "a": "A sealed class restricts which classes can extend it. This is useful when a hierarchy represents a limited set of important types.\n\nA sealed superclass can make this restriction clear in the code.\n\nA permitted subclass must declare whether it is final, sealed, or non-sealed. A final subclass cannot be extended further. A sealed subclass continues the restriction. A non-sealed subclass allows other classes to extend it.\n\n| Keyword | Purpose | Example |\n| --- | --- | --- |\n| sealed | Restricts subclasses | sealed class PortalRequest permits LoginRequest |\n| permits | Lists allowed subclasses | permits LoginRequest, PaymentRequest |\n| final | Stops further inheritance | final class LoginRequest |\n| non-sealed | Reopens inheritance | non-sealed class ReportRequest |"
  },
  {
    "t": "In implementing exception handling, define try, catch, finally, throw and throws",
    "a": "The try block contains code that may cause an exception.\n\nThe catch block handles a specific exception type.\n\nThe finally block contains cleanup code that should run whether an exception occurs or not.\n\nThis structure separates risky logic, recovery logic, and cleanup logic.\n\nThe throw keyword is used to throw an exception object from within a method.\n\nThe throws keyword is used in a method declaration to indicate that the method may propagate an exception to its caller."
  },
  {
    "t": "In applying defensive programming, why do we require Optional for null-safe handling?",
    "a": "Defensive programming means writing code that checks assumptions before processing data. One common problem is the use of null references. Optional is a container object that may contain a value or be empty. It makes the absence of a value explicit and encourages the code to handle that absence clearly.\n\n| Optional Method | Purpose | Portal Example |\n| --- | --- | --- |\n| Optional.of(value) | Creates an Optional when the value must not be null. | Required course code |\n| Optional.ofNullable(value) | Creates an Optional that may be empty if the value is null. | Optional email address |\n| isPresent() | Checks whether a value exists. | Check if guardian contact is available |\n| orElse(defaultValue) | Provides a fallback value. | Use \"Not Provided\" when email is missing |"
  },
  {
    "t": "Describe Collection framework overview",
    "a": "The Java Collection Framework is a set of interfaces and classes used to store and process groups of objects. It provides common operations such as adding elements, removing elements, searching for elements, iterating through values, and organizing data in different ways.\n\nThe Collection interface is the root interface for many collection types such as List, Set, and Queue. Map is also part of the collection framework, but it does not extend Collection because it stores key-value pairs instead of single elements.\n\n- A List stores elements in insertion order and allows duplicate values.\n- A Set stores only unique values.\n- A Map stores key-value pairs where each key is unique.\n- A Queue stores elements that are waiting for processing.\n\nThese interfaces allow code to be written at a higher level, while implementation classes provide the actual storage behavior. Implementation classes decide how data is stored internally.\n\n- ArrayList is commonly used when fast random (indexed) access is required.\n- HashSet stores unique values and does not guarantee iteration order.\n- TreeSet stores unique values in sorted order.\n- HashMap provides efficient key-based lookup and does not guarantee key ordering.\n- TreeMap stores key-value pairs sorted according to the natural ordering of keys (or a supplied Comparator)."
  },
  {
    "t": "In applying functional programming, brief about functional interfaces.",
    "a": "A functional interface is an interface that has exactly one abstract method. It can be implemented using a lambda expression. Java provides commonly used functional interfaces in the java.util.function package, such as Predicate, Function, Consumer, and Supplier. These interfaces are useful when behavior must be passed as a value.\n\n| Functional Interface | Purpose | Portal Example |\n| --- | --- | --- |\n| Predicate<T> | Tests a value and returns true or false. | Check whether marks are at least 50. |\n| Function<T, R> | Converts one type of value into another. | Convert Student object into student name. |\n| Consumer<T> | Accepts a value and performs an action. | Print a report line. |\n| Supplier<T> | Supplies a value without input. | Generate a default status message. |"
  },
  {
    "t": "While working with files, give overview of file handling",
    "a": "File handling is the process of storing data in files and retrieving data from files when required. File handling code should clearly identify the file location, open the file safely, process the data, close resources, and handle possible failures.\n\nA file operation may fail because the file does not exist, the folder is not available, permissions are missing, or the data format is not suitable for processing. For this reason, file processing is usually combined with exception handling and defensive validation.\n\n| File Task | Meaning | Student Portal Example |\n| --- | --- | --- |\n| Read file | Load existing data from a file. | Read uploaded result records. |\n| Write file | Store processed data in a file. | Write approved result summary. |\n| Append file | Add new data without removing existing content. | Add a new log entry. |\n| Check file | Verify whether a path or file is available. | Check whether upload file exists. |"
  },
  {
    "t": "Explain using the NIO.2 Path and Files API",
    "a": "The NIO.2 API provides the Path interface and the Files utility class for modern file and directory operations. A Path represents the location of a file or folder. Files contains static methods for reading, writing, checking, creating, copying, moving, and deleting files.\n\n| API Element | Purpose | Example Use |\n| --- | --- | --- |\n| Path.of() | Creates a path object. | Path.of(\"reports\", \"summary.txt\") |\n| Files.exists() | Checks whether a file or folder exists. | Check upload folder. |\n| Files.writeString() | Writes text to a file. | Write report summary. |\n| Files.readString() | Reads text from a file. | Read generated report. |\n| Files.createDirectories() | Creates required folders. | Create reports folder. |"
  }
]""")


def norm(t):
    t = html.unescape(t or "")
    return re.sub(r"\s+", " ", t).strip().lower()


def existing_stems():
    data = json.load(open(TEACHER, encoding="utf-8"))
    backup = os.path.join(BASE, "_backup", "teacher-questions.before-java-oop.json")
    os.makedirs(os.path.dirname(backup), exist_ok=True)
    if not os.path.exists(backup):
        with open(backup, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    out = []
    for s in data["subjects"]:
        for q in s["questions"]:
            out.append(norm(q["t"]))
    return set(out)


def main():
    data = json.load(open(TEACHER, encoding="utf-8"))
    backup = os.path.join(BASE, "_backup", "teacher-questions.before-java-oop.json")
    os.makedirs(os.path.dirname(backup), exist_ok=True)
    if not os.path.exists(backup):
        with open(backup, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    java = [s for s in data["subjects"] if s["key"] == "Java"][0]
    exact = existing_stems()
    added = 0
    skipped = []
    for i, item in enumerate(QA, 1):
        t = item["t"].strip()
        if norm(t) in exact:
            skipped.append(t)
            continue
        java["questions"].append({
            "ty": "essay",
            "t": t,
            "o": [],
            "a": [item["a"]],
            "sub": "long",
            "src": "Java OOP Q&A PDF · Q%02d" % i,
            "why": "Java OOP 主观题（带官方答案）",
        })
        exact.add(norm(t))
        added += 1
    with open(TEACHER, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(json.dumps({
        "added": added,
        "skipped": len(skipped),
        "java_teacher_total": len(java["questions"]),
    }, ensure_ascii=False, indent=2))
    for t in skipped:
        print("SKIP(dup):", t[:100])


if __name__ == "__main__":
    main()
