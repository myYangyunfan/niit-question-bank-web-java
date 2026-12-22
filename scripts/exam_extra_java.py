# -*- coding: utf-8 -*-
"""自编 Java 题（补齐 8 套仿真卷的缺口题量）：配对 match / 简答 descriptive / 论述 essay。
配对题以 pairs=[(左项, 右项), ...] 给出，右项顺序由组卷脚本确定性打乱并推导答案字母。
选题原则：与题库已有配对题不撞考点（题库已考：关键字、访问修饰符、异常关键字、JDK/JRE/JVM、
比较运算符、循环、基本类型、String 类、OOP 关键字、Stream、Optional、模块指令、包装类、
异常类、重载/重写、String 方法、现代语法、List/Map 方法、函数式接口、内部类）。"""

# 题库中选项被 PDF 解析截断的个别题：在卷面上恢复成完整选项（原题：选项 C 才是正确答案）
JAVA_OVERRIDES = {
    "pred-java-140": {
        "o": ["It makes the program shorter.",
              "It allows validation before the value is changed.",
              "It removes the need for constructors.",
              "It prevents any object from being created."],
        "a": ["B"],
    },
}


JAVA_MATCH = [
    ("Match each kind of variable with its scope and lifetime.", [
        ("local variable", "Declared inside a method and exists only during that call"),
        ("instance variable", "One copy per object, created when the object is created"),
        ("static variable", "One copy shared by the whole class, created when the class is loaded"),
        ("parameter", "Receives an argument and is visible only inside the method body"),
    ], "basics-vars"),

    ("Match each String method with the result it returns.", [
        ("trim()", "A copy of the string without leading and trailing whitespace"),
        ("split(\",\")", "An array of substrings cut at each matching delimiter"),
        ("replace(a, b)", "A copy in which every a is replaced by b"),
        ("toUpperCase()", "A copy of the string converted to capital letters"),
    ], "strings"),

    ("Match each java.util.ArrayList method with what it returns or does.", [
        ("size()", "Returns the number of elements in the list"),
        ("isEmpty()", "Returns true when the list contains no elements"),
        ("indexOf(x)", "Returns the index of the first occurrence of x, or -1"),
        ("contains(x)", "Returns true when the list holds an equal element"),
    ], "collections-list"),

    ("Match each java.util.HashMap method with its behaviour.", [
        ("put(k, v)", "Adds a new key-value pair or updates the value of an existing key"),
        ("get(k)", "Returns the value for the key, or null if the key is absent"),
        ("containsKey(k)", "Checks whether the map contains the given key"),
        ("keySet()", "Returns a Set view of all keys in the map"),
    ], "collections-map"),

    ("Match each JUnit assertion with what it checks.", [
        ("assertEquals(expected, actual)", "Fails when the two values are not equal"),
        ("assertTrue(condition)", "Fails when the condition is false"),
        ("assertNull(object)", "Fails when the reference is not null"),
        ("assertThrows(Exception.class, code)", "Fails unless the code throws the expected exception"),
    ], "testing"),

    ("Match each generics term with its meaning.", [
        ("<T>", "A type parameter declared by a generic class or method"),
        ("List<? extends Number>", "Upper-bounded wildcard: Number or any subclass of Number"),
        ("List<? super Integer>", "Lower-bounded wildcard: Integer or any superclass of Integer"),
        ("type erasure", "The compiler removes generic type information in the compiled bytecode"),
    ], "generics"),

    ("Match each terminal Stream operation with what it produces.", [
        ("toList()", "A List holding the remaining elements"),
        ("count()", "The number of remaining elements as a long"),
        ("findFirst()", "An Optional holding the first remaining element"),
        ("reduce()", "A single combined value built from all elements"),
    ], "streams"),

    ("Match each collection interface with its characteristic.", [
        ("List", "Ordered collection that allows duplicate elements"),
        ("Set", "Collection that contains no duplicate elements"),
        ("Map", "Stores key-value pairs and is not part of the Collection hierarchy"),
        ("Queue", "Usually orders elements in first-in first-out (FIFO) order"),
    ], "collections-overview"),

    ("Match each OOP concept with its definition.", [
        ("Encapsulation", "Binds data and methods together and hides fields behind private access"),
        ("Inheritance", "Lets a subclass reuse the members of a parent class"),
        ("Polymorphism", "Lets the same method call behave differently depending on the object"),
        ("Abstraction", "Exposes essential features while hiding implementation details"),
    ], "oop-pillars"),

    ("Match each JVM memory area with what it stores.", [
        ("Stack", "Method call frames, local variables and object references"),
        ("Heap", "Objects and arrays, managed by the garbage collector"),
        ("Method area", "Class metadata, static variables and compiled bytecode"),
        ("PC register", "The address of the instruction the thread will execute next"),
    ], "jvm"),

    ("Match each java.util.Optional method with its behaviour.", [
        ("Optional.empty()", "Returns an Optional that holds no value"),
        ("Optional.of(value)", "Wraps a non-null value and throws NullPointerException for null"),
        ("orElseThrow()", "Returns the value or throws an exception when the Optional is empty"),
        ("flatMap(fn)", "Applies a function that itself returns an Optional and flattens the result"),
    ], "optional"),

    ("Match each JDK tool with its function.", [
        ("javac", "Compiles .java source files into .class bytecode files"),
        ("java", "Launches the JVM and runs a compiled class"),
        ("javadoc", "Generates HTML documentation from source comments"),
        ("jar", "Packages classes and resources into an archive file"),
    ], "tools"),

    ("Match each thread state with its meaning.", [
        ("New", "Thread object created but start() has not been called"),
        ("Runnable", "Thread is ready to run and waiting for the CPU scheduler"),
        ("Blocked", "Thread is waiting to acquire an object monitor lock"),
        ("Terminated", "Thread has finished executing run()"),
    ], "threads"),

    ("Match each sorting-related type or method with its role.", [
        ("Comparable<T>", "Interface implemented by the class that defines its natural order"),
        ("Comparator<T>", "Standalone functional interface that defines an external order"),
        ("compareTo(T o)", "Compares the current object with the argument o"),
        ("compare(T a, T b)", "Compares two arguments and returns a negative, zero or positive int"),
    ], "collections-sort"),

    ("Match each Integer method with what it returns.", [
        ("Integer.parseInt(s)", "A primitive int parsed from the string s"),
        ("Integer.valueOf(s)", "An Integer object holding the parsed value"),
        ("intValue()", "The value of the Integer object as a primitive int"),
        ("Integer.toString(i)", "A String representation of the int i"),
    ], "wrapper"),

    ("Match each error or garbage-collection term with its meaning.", [
        ("StackOverflowError", "Thrown when recursion exhausts the call stack"),
        ("OutOfMemoryError", "Thrown when the JVM cannot allocate more heap memory"),
        ("Garbage collector", "Automatically frees objects that are no longer reachable"),
        ("System.gc()", "Suggests that the JVM run garbage collection"),
    ], "gc"),

    ("Match each interface method kind with its description.", [
        ("default method", "Method with a body that implementing classes may override"),
        ("static method", "Method called through the interface name, not through an object"),
        ("private method", "Helper method inside an interface used only by its own code"),
        ("abstract method", "Body-less method that implementing classes must define"),
    ], "oop-interface"),

    ("Match each operator or construct with its meaning.", [
        ("++", "Increments a variable by one"),
        ("%", "Returns the remainder of an integer division"),
        ("?:", "Ternary operator that chooses between two values"),
        ("(int)", "Explicit cast that narrows a value to int"),
    ], "operators"),

    ("Match each array or input helper with its function.", [
        ("Scanner.nextInt()", "Reads an int value from the keyboard input"),
        ("array.length", "Stores the number of elements in an array"),
        ("Arrays.toString(a)", "Returns a readable string showing the array contents"),
        ("Arrays.sort(a)", "Sorts the array into ascending order in place"),
    ], "arrays-input"),

    ("Match each StringBuilder method with its action.", [
        ("append(x)", "Adds the text of x to the end of the builder"),
        ("insert(i, x)", "Inserts x at position i"),
        ("reverse()", "Reverses the characters in the builder"),
        ("deleteCharAt(i)", "Removes the character at index i"),
    ], "strings-builder"),

    ("Match each constructor-related term with its meaning.", [
        ("default constructor", "No-argument constructor supplied automatically when none is declared"),
        ("parameterised constructor", "Constructor that receives arguments to initialise fields"),
        ("this(args)", "Calls another constructor of the same class"),
        ("super(args)", "Calls a constructor of the parent class"),
    ], "constructors"),

    ("Match each exception-handling feature with its role.", [
        ("try-with-resources", "Closes AutoCloseable resources automatically at the end of the block"),
        ("multi-catch", "Handles several exception types in one catch block using the | operator"),
        ("throws clause", "Declares in the method signature the exceptions the method may pass on"),
        ("suppressed exception", "Attached to the original exception when closing a resource also fails"),
    ], "exceptions-handling"),

    ("Match each NIO.2 class with its role.", [
        ("Path", "Represents the location of a file or directory"),
        ("Files", "Utility class with static methods such as readAllLines and exists"),
        ("Paths", "Factory class whose get() method creates Path objects"),
        ("File", "Older java.io class that represents file metadata"),
    ], "io"),

    ("Match each Java package with what it provides.", [
        ("java.util", "Collections, Scanner and other utility classes"),
        ("java.io", "Stream-based reading and writing of files and data"),
        ("java.time", "Date and time classes such as LocalDate and Duration"),
        ("java.util.function", "Functional interfaces such as Function, Consumer and Predicate"),
    ], "packages"),

    ("Match each part of a method declaration with its meaning.", [
        ("access modifier", "Controls which classes are allowed to call the method"),
        ("return type", "The type of value sent back to the caller, or void"),
        ("parameter list", "The types and names of the inputs written in parentheses"),
        ("throws clause", "The checked exceptions the method may pass to its caller"),
    ], "methods-signature"),

    ("Match each java.time class with its role.", [
        ("LocalDate", "A date without a time, such as 2026-12-22"),
        ("LocalTime", "A time of day without a date, such as 14:30"),
        ("LocalDateTime", "Both a date and a time without a time zone"),
        ("DateTimeFormatter", "Formats and parses dates and times as text"),
    ], "java-time"),

    ("Match each kind of type conversion with its rule.", [
        ("widening conversion", "Automatic conversion to a wider type, e.g. int to double"),
        ("narrowing conversion", "Explicit cast to a smaller type that may lose information"),
        ("autoboxing", "Automatic conversion from a primitive to its wrapper object"),
        ("unboxing", "Automatic conversion from a wrapper object to a primitive"),
    ], "conversions"),

    ("Match each part of a record declaration with its role.", [
        ("record header", "Lists the components with their names and types"),
        ("compact constructor", "Validates or normalises the components without repeating the parameter list"),
        ("accessor method", "Method named after a component, e.g. x(), that returns its value"),
        ("generated methods", "equals, hashCode and toString created automatically from all components"),
    ], "record-parts"),
]


JAVA_DESCRIPTIVE = [
    ("What is bytecode?",
     "Bytecode is the platform-independent instruction set produced by the Java compiler (javac) and stored in .class files; it is executed by the JVM on any machine that has a compatible JVM.", "jvm"),
    ("What is the difference between a local variable and an instance variable?",
     "A local variable is declared inside a method or block and exists only while that block executes; an instance variable is declared in a class, every object has its own copy, and it gets a default value.", "basics-vars"),
    ("What is the role of the super keyword?",
     "super refers to the immediate parent class: super.field or super.method() accesses parent members, and super(...) calls the parent constructor as the first statement of a subclass constructor.", "oop-inheritance"),
    ("Define method overriding and state one rule that an overriding method must follow.",
     "Method overriding is a subclass providing its own implementation of a method inherited from a parent class with the same name, parameter list and return type; the overriding method cannot reduce the visibility of the parent method.", "oop-inheritance"),
    ("What is an abstract class?",
     "A class declared with abstract cannot be instantiated and may declare abstract methods that have no body; every concrete subclass must implement those methods.", "oop-abstract"),
    ("What is a wrapper class? Give one example.",
     "A wrapper class wraps a primitive value inside an object, for example Integer wraps int and Double wraps double; this allows primitives to be used with collections and generics.", "wrapper"),
    ("What does the toString() method do?",
     "toString() returns a String representation of an object; the default version prints the class name and hash code, so classes normally override it to return readable field values.", "oop-object"),
    ("What is casting in Java?",
     "Casting converts a value from one type to another: widening (int to double) happens automatically, while narrowing (double to int) needs an explicit cast and may lose information.", "basics-types"),
    ("What is the difference between break and continue?",
     "break exits the nearest loop or switch immediately, while continue skips the remaining statements of the current iteration and starts the next iteration of the loop.", "control-flow"),
    ("What is an enum in Java?",
     "An enum is a special type that defines a fixed set of named constants, for example enum Day { MON, TUE, WED }; the constants are type-safe objects and cannot be reassigned to other values.", "modern-java"),
    ("What is a record in Java?",
     "A record is a compact immutable class whose components are listed in its header, for example record Point(int x, int y) {}; the compiler generates the constructor, accessor methods, equals, hashCode and toString.", "modern-java"),
    ("What is a sealed class?",
     "A sealed class uses the permits clause to restrict which classes may extend it; every permitted subclass must be declared final, sealed or non-sealed.", "modern-java"),
    ("Define a functional interface and name one example from the JDK.",
     "A functional interface is an interface with exactly one abstract method; examples from the JDK are Runnable, Comparator and Predicate, and it can be implemented by a lambda expression.", "functional"),
    ("What is a lambda expression? Give its syntax.",
     "A lambda expression is a short anonymous function written as (parameters) -> body that implements a functional interface, for example x -> x * x or (a, b) -> a + b.", "lambda"),
    ("What is the difference between throw and throws?",
     "throw is a statement that raises an exception object inside a method body, while throws is written in the method signature to declare that the method may pass on the listed exceptions.", "exceptions-handling"),
    ("What is the role of the finally block?",
     "A finally block always executes after the try block, whether an exception occurred or not, so it is used to release resources such as files, streams or database connections.", "exceptions-handling"),
    ("What is Optional in Java?",
     "Optional is a container object that may or may not hold a value; it is used as a return type to represent a missing result and avoid NullPointerException, with methods such as isPresent(), orElse() and ifPresent().", "optional"),
    ("What is a checked exception?",
     "A checked exception is an exception that the compiler forces the programmer to deal with, such as IOException; it must be caught in a try-catch block or declared with throws.", "exceptions"),
    ("Why is StringBuilder preferred over String in loops?",
     "String is immutable, so every concatenation creates a new object; StringBuilder is mutable, so append() modifies the same buffer and avoids the cost of repeated object creation.", "strings"),
    ("What are autoboxing and unboxing?",
     "Autoboxing is the automatic conversion of a primitive into its wrapper object (int to Integer); unboxing is the automatic conversion of a wrapper object back into a primitive.", "wrapper"),
    ("What does the var keyword do in Java?",
     "var lets the compiler infer the static type of a local variable from its initializer, for example var n = 10; declares an int; it can only be used for local variables and the variable is still statically typed.", "modern-java"),
    ("What is a default method in an interface?",
     "A default method is an interface method with a body declared using the default keyword; it allows interfaces to add new behaviour without breaking existing implementing classes, which may override it.", "oop-interface"),
    ("What is the difference between an array and an ArrayList?",
     "An array has a fixed size, is created with new, and its length is read through the length field; ArrayList has a dynamic size and provides methods such as add(), get(), remove() and size().", "collections-list"),
    ("What is the purpose of a Comparator?",
     "Comparator is a functional interface with the method compare(a, b) that defines an ordering for objects from outside the class, so it can be passed to sort() or Collections.sort() to sort by a chosen field.", "collections-sort"),
    ("What is a static block?",
     "A static block, written static { ... } inside a class, executes once when the class is first loaded by the JVM and is used to initialise static fields that need more than a simple assignment.", "static"),
    ("What is the difference between StringBuffer and StringBuilder?",
     "Both are mutable character sequences; StringBuffer is synchronized and therefore thread-safe but slower, while StringBuilder is faster and not thread-safe, so it is preferred in single-threaded code.", "strings-family"),
    ("What is the difference between method overloading and method overriding?",
     "Overloading means several methods in the same class share a name but differ in parameter lists (compile-time polymorphism); overriding means a subclass redefines a parent method with the same signature (runtime polymorphism).", "oop-overload"),
    ("What is the purpose of the this keyword?",
     "this refers to the current object: it accesses instance fields when they are shadowed by parameters, calls another constructor of the same class with this(...), and passes the current object to other methods.", "oop-this"),
    ("What is JUnit?",
     "JUnit is a Java framework for unit testing: each test method is annotated with @Test, checks the expected result with assertions such as assertEquals(expected, actual), and follows the Arrange-Act-Assert pattern.", "testing"),
    ("What is a generic type?",
     "A generic type takes a type parameter, for example ArrayList<String> or class Box<T>; the compiler then checks the type at compile time and removes the need for explicit casts, which catches errors earlier.", "generics"),
    ("What is exception propagation?",
     "When a method does not catch an exception, the exception is passed up to its caller; the JVM searches up the call stack for a matching catch block, and if none exists the program terminates with a stack trace.", "exceptions-handling"),
]


JAVA_ESSAY = [
    ("Explain the static keyword in Java. Discuss static fields, static methods, static blocks and static nested classes with examples.",
     "A static member belongs to the class itself, not to any particular object, and is created once when the class is loaded.\n\nStatic field: one copy shared by all objects, for example static int count = 0; is incremented in the constructor to count created objects.\n\nStatic method: called through the class name without an object, for example Math.max(3, 5); it can access only static members directly and cannot use this.\n\nStatic block: static { ... } runs once when the class is loaded and is used to initialise static fields.\n\nStatic nested class: declared as static class Inner inside Outer; it can be created without an Outer instance (Outer.Inner x = new Outer.Inner();) and cannot access instance members of the outer class directly.", "static"),
    ("Explain constructor overloading and constructor chaining using this() and super(). Why do constructors have no return type?",
     "A constructor has the same name as its class and initialises a new object. It has no return type because it never returns a value and cannot be called like a method: it runs only when an object is created with new, and the new expression produces the reference.\n\nConstructor overloading: a class may declare several constructors with different parameter lists, for example Student() and Student(String name, int age); the compiler chooses the matching constructor from the arguments.\n\nConstructor chaining: this(...) calls another constructor of the same class and super(...) calls a constructor of the parent class; both must be the first statement of the constructor. For example public Student() { this(\"Unknown\", 0); } reuses the parameterised constructor and avoids duplicated initialisation code. Every subclass constructor calls a parent constructor first, implicitly with super() when it is not written.\n\nIf no constructor is declared, Java supplies a default no-argument constructor; once any constructor is written, this default is not generated automatically.", "constructors"),
    ("Explain how a user-defined exception is created and how exceptions propagate through the call stack. Illustrate with a short code example.",
     "A user-defined exception is a class that extends Exception (checked) or RuntimeException (unchecked).\n\nclass InsufficientBalanceException extends Exception {\n  InsufficientBalanceException(String message) { super(message); }\n}\n\nIt is raised with an explicit throw statement inside a method and handled with a matching catch block:\n\ntry { withdraw(500); }\ncatch (InsufficientBalanceException e) { System.out.println(e.getMessage()); }\n\nPropagation: when a method throws an exception and does not catch it, the exception leaves the method and the JVM looks for a matching catch block in the caller, then in the caller's caller, and so on up the call stack. Each finally block on the way still runs before control leaves that method. If no method in the chain catches the exception, the JVM prints the stack trace and the program terminates abnormally. This is why a method that throws a checked exception must either catch it or declare it with throws.", "exceptions"),
    ("Explain wrapper classes, autoboxing and unboxing in Java. Explain why Integer a = 127; Integer b = 127; a == b is true but Integer c = 1000; Integer d = 1000; c == d is false.",
     "Every primitive type has a wrapper class: int-Integer, double-Double, char-Character, boolean-Boolean. Wrapper objects are needed where objects are required, such as generics and collections (ArrayList<Integer>), and they provide useful methods like Integer.parseInt() and Double.toString().\n\nAutoboxing: automatic conversion of a primitive to its wrapper, for example Integer x = 5; the compiler inserts Integer.valueOf(5). Unboxing: automatic conversion back, for example int y = x; the compiler inserts x.intValue().\n\nCaching: the Integer class caches the objects for values -128 to 127. Therefore Integer a = 127; Integer b = 127; makes both variables refer to the same cached object, so a == b is true. The value 1000 is outside the cache, so each autoboxing creates a new Integer object and c == d is false because == compares references. Wrapper values must be compared with equals(), which compares the numeric values.", "wrapper"),
    ("Explain try-with-resources and how it improves on try-catch-finally for closing resources. Give a short example.",
     "try-with-resources declares one or more resources in parentheses after try; each resource must implement AutoCloseable, for example BufferedReader, Scanner or FileInputStream. The JVM closes each resource automatically when the try block ends, whether it finishes normally or because of an exception, in the reverse order of declaration.\n\ntry (BufferedReader br = new BufferedReader(new FileReader(\"data.txt\"))) {\n  System.out.println(br.readLine());\n} catch (IOException e) {\n  System.out.println(e.getMessage());\n}\n\nCompared with try-catch-finally, no finally block can be forgotten and no null check is needed before calling close(). If closing the resource also throws an exception, it is attached to the original exception as a suppressed exception instead of hiding it, so the real cause is not lost.", "exceptions-handling"),
]
