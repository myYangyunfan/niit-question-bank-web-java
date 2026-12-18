# Java Review – Fill in the blanks for Final Exam（PDF）解析

- 源文件：`java/Java Review - Fill in the blanks - for Final Exam.pdf`（4 页）
- 来源：Object Oriented Programming in Java · Fill in the blanks (Final Exam Review)
- 题型：填空题
- 题数：64 题，全部带官方答案（原 PDF 为 `Ans:` 行）
- 备注：PDF 原题带编号 1–64，答案用 `Ans:` 标注；本表按原编号排列。

---

| # | 题干 | 答案 |
| --- | --- | --- |
| 1 | A ___________ defines the structure and behavior of an entity, while an ___________ represents a real instance of that class. | class, object |
| 2 | Java programs are compiled into an intermediate form known as ___________. | bytecode |
| 3 | A Java program is written in a ___________ source file and compiled into a ___________ file containing bytecode. | ‘.java’, ‘.class’ |
| 4 | To improve performance, the JVM uses a ___________ compiler. | Just-In-Time |
| 5 | ___________ stores objects created during program execution. | Heap Memory |
| 6 | A reserved word with a predefined language meaning is called ___________. | keywords |
| 7 | A ___________ is a named memory location that stores a value. | variable |
| 8 | Java uses the ___________ keyword to create constants. | final |
| 9 | ___________ are object-based versions of primitive types. | Wrapper classes |
| 10 | ___________ is the automatic conversion of a primitive value into its corresponding wrapper object. | Autoboxing |
| 11 | ___________ decides the order in which operators are evaluated in an expression. | Operator precedence |
| 12 | ___________ is a fixed-size group of values of the same data type. | Array |
| 13 | ___________ sorts values in ascending order. | Arrays.sort(array) |
| 14 | A ___________ object represents a sequence of characters and its values are immutable. | String |
| 15 | ___________ stores a date without time, ___________ stores time without date, and ___________ stores both date and time. | LocalDate, LocalTime, LocalDateTime |
| 16 | ___________ are patterns used to check whether text follows a required structure | Regular expressions |
| 17 | An ___________ is an actual instance created from a class. | object |
| 18 | ___________ hold object data, while ___________ perform operations using that data. | Fields, methods |
| 19 | The ___________ creates an object in memory and returns a reference to that object. | new operator |
| 20 | ___________ means defining more than one constructor in the same class with different parameter lists. | Constructor overloading |
| 21 | ___________ control where a class, field, constructor, or method can be accessed. | Access modifiers |
| 22 | ___________ allows one class to reuse fields and methods from another class. | Inheritance |
| 23 | ___________ means one reference type can point to different object types, and the method that runs depends on the actual object. | Polymorphism |
| 24 | An ___________ defines behavior that a class agrees to implement | interface |
| 25 | An ___________ is a special Java type used to define a fixed set of named constants. | enum |
| 26 | A ___________ is a compact Java type designed to model immutable data. | record |
| 27 | A ___________ restricts which classes can extend it. | sealed class |
| 28 | A ___________ must declare whether it is final, sealed, or non-sealed. | permitted subclass |
| 29 | Pattern matching for ___________checks whether an object is of a certain type and, when the check succeeds, creates a variable of that type. | instanceof |
| 30 | A ___________ allows code to match a record and extract its component values in the same operation. | record pattern |
| 31 | ___________ works with reference types and is commonly used in inheritance hierarchies. | Object casting |
| 32 | ___________ is declared inside another class and is not static. | Regular inner class |
| 33 | An ___________ is a serious problem usually outside normal application control. | error |
| 34 | An ___________ is a condition that occurs during program execution and can be handled by application code. | exception |
| 35 | ___________ are usually caused by programming mistakes or invalid runtime conditions and are not forced by the compiler. | Unchecked exceptions |
| 36 | The ___________ contains clean-up code that should run whether an exception occurs or not. | finally block |
| 37 | The ___________ keyword is used to throw an exception object from within a method. | throw |
| 38 | A ___________ is a user-defined exception class. | custom exception |
| 39 | A ___________ verifies a small unit of program behavior, typically a single method or class. | unit test |
| 40 | The ___________ is a set of interfaces and classes used to store and process groups of objects. | Java Collection Framework |
| 41 | The ___________ is the root interface for many collection types such as List, Set, and Queue. | Collection interface |
| 42 | A ___________ stores elements in insertion order and allows duplicate values. | List |
| 43 | ___________ is commonly used when fast random (indexed) access is required. | ArrayList |
| 44 | ___________ stores unique values and does not guarantee iteration order. | HashSet |
| 45 | ___________ stores unique values in sorted order. | TreeSet |
| 46 | ___________ provides efficient key-based lookup and does not guarantee key ordering. | HashMap |
| 47 | ___________ stores key-value pairs sorted according to the natural ordering of keys (or a supplied Comparator). | TreeMap |
| 48 | Collections can be traversed using a ___________ when every element needs to be read. | for-each loop |
| 49 | ___________ is a class that works with a type parameter. | Generic class |
| 50 | In th context of generics, ___________ limits the unknown type to a range of types. | Bounded wildcard |
| 51 | A ___________ is an interface that has exactly one abstract method. | functional interface |
| 52 | A ___________ provides a short way to write behavior for a functional interface. | lambda expression |
| 53 | The ___________ processes data as a sequence of operations. | Stream API |
| 54 | ___________ such as filter(), map(), and sorted() describe processing steps. | Intermediate operations |
| 55 | ___________ such as collect(), toList(), forEach(), and reduce() produce the final result or action. | Terminal operations |
| 56 | ___________ is the process of storing data in files and retrieving data from files when required. | File handling |
| 57 | ___________ will add new data without removing existing content. | Append file |
| 58 | ___________ will verify whether a path or file is available. | Check file |
| 59 | ___________ and ___________ improve text processing by reading and writing larger blocks internally. | BufferedReader, BufferedWriter |
| 60 | The NIO.2 API provides the ___________ interface and the ___________ utility class for modern file and directory operations. | Path, Files |
| 61 | ___________ is the process of converting an object into a byte form so that it can be stored or transferred. | Serialization |
| 62 | ___________ class writes objects to an output stream. | ObjectOutputStream |
| 63 | A ___________ is a path of execution inside a program. | Thread |
| 64 | ___________ is a task that can be given to a thread. | Runnable |
