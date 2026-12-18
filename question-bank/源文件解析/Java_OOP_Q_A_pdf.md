# Object Oriented Programming in Java – Sample Q & A（PDF）解析

- 源文件：`java/Object Oriented Programming in Java Question and Answers.pdf`（6 页）
- 来源：Object Oriented Programming in Java · Sample Question and Answers
- 题型：主观问答题（Question / Ans）
- 题数：16 题，全部带官方答案
- 用途：简答题背诵材料；可酌情并入题库 essay 类

---

## Q1. Describe JVM, JRE, JDK and Their Roles.

A Java program is written in a ‘.java’ source file and compiled into a ‘.class’ file containing bytecode. The JVM executes this bytecode on the target system. The JRE provides the JVM and runtime libraries required to run Java applications. The JDK includes the JRE along with development tools such as ‘javac’ , ‘java’, and ‘jshell’. Therefore, a learner or developer should install the JDK, not only the runtime. Term Full Form Main Purpose Important Tools / Components When It Is Used JVM Java Virtual Machine Executes Java bytecode and converts it into instructions that can run on the operating system and hardware. Class loader, bytecode verifier, execution engine, Just-In-Time compiler Used whenever a compiled Java program is executed. JRE Java Runtime Environment Provides the environment required to run Java applications. It includes the JVM and standard runtime libraries. JVM, core libraries, runtime support files Used when a system needs to run Java programs but does not need to compile or develop them. JDK Java Development Kit Provides the complete set of tools required to develop, compile, test, and run Java programs. javac, java, jshell, JRE, development tools, standard libraries Used when writing, compiling, testing, and running Java programs during development

---

## Q2. Write about basic JVM Memory Areas

While executing a Java program, the JVM uses different memory areas to manage classes, objects, method calls, and temporary values.

The Method Area stores class-level information such as class names, method details, field details, and other metadata loaded by the JVM. When a class is loaded, its structural information is placed in this area.

Heap Memory stores objects created during program execution. For example, when an object is created using the new keyword, memory for that object is allocated in the heap. Heap memory is shared across the application.

Stack Memory stores method calls, local variables, and temporary values. Each time a method is called, a new stack frame is created. When the method finishes execution, its stack frame is removed.

Garbage Collection is the JVM process that automatically removes unused objects from heap memory. This helps reduce manual memory-management work and improves program reliability.

---

## Q3. Write about Autoboxing and Unboxing

Autoboxing is the automatic conversion of a primitive value into its corresponding wrapper object. Ex: Integer x = 10;

Unboxing is the automatic conversion of a wrapper object back into its primitive value. Ex: int y = x; These conversions help Java work smoothly when primitive values and object-based APIs are used together. Autoboxing and unboxing reduce the amount of conversion code required.

---

## Q4. Describe the below control statements

1. if and if...else Constructs 2. the switch Statement 3. the switch Expressions 4. for, while and do...while Loops Answer: Control flow decides which statements should be executed and which statements should be skipped. 1. if and if...else Constructs The if statement is used when a block of code should run only if a condition is true. The if...else construct is used when one block should run if the condition is true and another block should run if the condition is false. 2. the switch Statement The switch statement is useful when a program must choose one action from several fixed options. Instead of writing many if...else if conditions for menu choices, a switch statement can make the code cleaner. A switch statement commonly uses break to stop execution after a matching case is completed. If break is omitted in the traditional switch statement, execution may continue into the next case. This behavior is called fall-through. 3. the switch Expressions A switch expression is a modern form of switch that can produce a value. It uses arrow labels and reduces the need for break statements in common cases. Switch expressions are useful when a program must choose and assign a result based on a fixed set of values. 4. for, while and do...while Loops A loop is used when a group of statements must be executed repeatedly. A program may process several student records, calculate totals for multiple subjects, allow repeated login attempts, or display a menu until the user chooses to exit. a. A for loop is suitable when the number of repetitions is known. b. A while loop is suitable when repetition depends on a condition checked before each execution. c. A do...while loop executes the loop body at least once and then checks the condition.

---

## Q5. Write about Manipulating Arrays

An array is useful when the number of values is known and the values belong to the same category. For example, five subject marks can be stored in one int array, and each mark can be accessed using an index. Java array indexes begin at 0, so the first value is stored at index 0 and the last value is stored at length - 1. Creating one-dimensional arrays A one-dimensional array stores values in a single row. It is commonly used for lists such as marks, student IDs, attendance percentages, or fee amounts. The array size is fixed after creation. Therefore, the programmer should decide the required number of elements before creating the array. Syntax dataType[] arrayName = new dataType[size]; arrayName[index] = value; dataType value = arrayName[index]; Creating two-dimensional arrays A two-dimensional array stores values in rows and columns. It is useful for table-like data. In the EduServe portal, a two-dimensional array can represent marks of multiple students in multiple subjects, attendance values across students and months, or semester-wise fee status. The first index usually represents the row, and the second index represents the column. Syntax dataType[][] arrayName = new dataType[rows][columns]; arrayName[rowIndex][columnIndex] = value;

---

## Q6. Write about String, StringBuffer and StringBuilder classes.

Java provides the String class for text values and additional classes such as StringBuilder and StringBuffer for building or modifying text repeatedly.

String is a class used to store text. A String object represents a sequence of characters. String values are immutable, which means their content cannot be changed after creation. When a method appears to modify a String, Java actually creates a new String value. Syntax String variableName = "text value"; int size = variableName.length();

StringBuffer is mutable and synchronized and is typically used to share text modification in synchronized contexts

When a program repeatedly adds text, using String concatenation many times can create unnecessary temporary objects. StringBuilder provides a mutable sequence of characters and is commonly used when text must be built step by step inside a single thread. StringBuilder is also mutable, but its methods are synchronized. For ordinary console programs, StringBuilder is usually sufficient.

---

## Q7. Describe about Method overloading and overriding

Method overloading means defining multiple methods with the same name but different parameter lists in the same class. Method overriding means redefining a superclass method in a subclass with the same method signature. Overloading supports different input forms, while overriding supports role-specific behavior. Feature Overloading Overriding Location Same class Subclass redefines superclass method Parameter list Must be different Must be the same Purpose Supports multiple input forms Supports specialized behavior Example printReport() and printReport(String type) StudentUser.displayRole() overrides PortalUser.displayRole()

---

## Q8. Describe Interfaces including default, static and private methods

An interface defines behavior that a class agrees to implement. Default methods provide reusable behavior to implementing classes. Static methods belong to the interface itself. Private methods support reusable logic inside the interface. Interface Method Type Meaning Example abstract method Must be implemented by the implementing class boolean validate() default method Provides reusable behavior to implementing classes printValidationStatus() static method Called using the interface name Validatable.ruleInformation() private method Used only inside the interface formatMessage()

---

## Q9. Explain Enums and their use cases

An enum is a special Java type used to define a fixed set of named constants. Enums are useful when a value must be selected from a known list. Using enums avoids spelling mistakes that can occur with string values. Ex: A program that uses the text value "Approved" may also accidentally receive "approved", "APPROVE", or "Aprroved". An enum limits the value to the constants declared inside the enum type. Enums should be used when a variable is expected to hold one value from a fixed and meaningful set. They make the program easier to read and reduce errors caused by unplanned text values.

---

## Q10. Explain Sealed classes and its permitted subclasses

A sealed class restricts which classes can extend it. This is useful when a hierarchy represents a limited set of important types. A sealed superclass can make this restriction clear in the code. A permitted subclass must declare whether it is final, sealed, or non-sealed. A final subclass cannot be extended further. A sealed subclass continues the restriction. A non-sealed subclass allows other classes to extend it. Keyword Purpose Example Sealed Restricts subclasses sealed class PortalRequest permits LoginRequest permits Lists allowed subclasses permits LoginRequest, PaymentRequest final Stops further inheritance final class LoginRequest non-sealed Reopens inheritance non-sealed class ReportRequest

---

## Q11. In implementing exception handling, define try, catch, finally, throw and throws

The try block contains code that may cause an exception. The catch block handles a specific exception type. The finally block contains cleanup code that should run whether an exception occurs or not. This structure separates risky logic, recovery logic, and cleanup logic. The throw keyword is used to throw an exception object from within a method. The throws keyword is used in a method declaration to indicate that the method may propagate an exception to its caller.

---

## Q12. In applying defensive programming, why do we require Optional for null-safe

handling? Answer: Defensive programming means writing code that checks assumptions before processing data. One common problem is the use of null references. Optional is a container object that may contain a value or be empty. It makes the absence of a value explicit and encourages the code to handle that absence clearly. Optional Method Purpose Portal Example Optional.of(value) Creates an Optional when the value must not be null. Required course code Optional.ofNullable(value) Creates an Optional that may be empty if the value is null. Optional email address isPresent() Checks whether a value exists. Check if guardian contact is available orElse(defaultValue) Provides a fallback value. Use "Not Provided" when email is missing

---

## Q13. Describe Collection framework overview

The Java Collection Framework is a set of interfaces and classes used to store and process groups of objects. It provides common operations such as adding elements, removing elements, searching for elements, iterating through values, and organizing data in different ways. The Collection interface is the root interface for many collection types such as List, Set, and Queue. Map is also part of the collection framework, but it does not extend Collection because it stores key-value pairs instead of single elements.

A List stores elements in insertion order and allows duplicate values.

A Set stores only unique values.

A Map stores key-value pairs where each key is unique.

A Queue stores elements that are waiting for processing. These interfaces allow code to be written at a higher level, while implementation classes provide the actual storage behavior. Implementation classes decide how data is stored internally.

ArrayList is commonly used when fast random (indexed) access is required. HashSet stores unique values and does not guarantee iteration order.

TreeSet stores unique values in sorted order.

HashMap provides efficient key-based lookup and does not guarantee key ordering.

TreeMap stores key-value pairs sorted according to the natural ordering of keys (or a supplied Comparator).

---

## Q14. In applying functional programming, brief about functional interfaces.

A functional interface is an interface that has exactly one abstract method. It can be implemented using a lambda expression. Java provides commonly used functional interfaces in the java.util.function package, such as Predicate, Function, Consumer, and Supplier. These interfaces are useful when behavior must be passed as a value. Functional Interface Purpose Portal Example Predicate<T> Tests a value and returns true or false. Check whether marks are at least 50. Function<T, R> Converts one type of value into another. Convert Student object into student name. Consumer<T> Accepts a value and performs an action. Print a report line. Supplier<T> Supplies a value without input. Generate a default status message.

---

## Q15. While working with files, give overview of file handling

File handling is the process of storing data in files and retrieving data from files when required. File handling code should clearly identify the file location, open the file safely, process the data, close resources, and handle possible failures. A file operation may fail because the file does not exist, the folder is not available, permissions are missing, or the data format is not suitable for processing. For this reason, file processing is usually combined with exception handling and defensive validation. File Task Meaning Student Portal Example Read file Load existing data from a file. Read uploaded result records. Write file Store processed data in a file. Write approved result summary. Append file Add new data without removing existing content. Add a new log entry. Check file Verify whether a path or file is available. Check whether upload file exists.

---

## Q16. Explain using the NIO.2 Path and Files API

The NIO.2 API provides the Path interface and the Files utility class for modern file and directory operations. A Path represents the location of a file or folder. Files contains static methods for reading, writing, checking, creating, copying, moving, and deleting files. API Element Purpose Example Use Path.of() Creates a path object. Path.of(”reports”, ”summary .txt”) Files.exists() Checks whether a file or folder exists. Check upload folder. Files.writeString() Writes text to a file. Write report summary. Files.readString() Reads text from a file. Read generated report. Files.createDirectories() Creates required folders. Create reports folder.

---
