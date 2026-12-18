# Java MCQs Review Questions（PDF）解析

- 源文件：`java/Java MCQs Review Questions.pdf`（12 页）
- 来源：Object Oriented Programming in Java · Review Questions – MCQs
- 题型：单选题
- 题数：131 题（全部带 4 个选项）
- 答案：**原 PDF 不含答案**（全文 0 处 Answer / Ans）。答案需另找；题干与选项已完整还原。
- 结构还原：按 PDF 坐标重建双列/四列选项布局；已修正 3 处排版导致的列归属错误（#33/#55/#62）。

---

## 单选题（131 题）

| # | 题干 | 选项 |
| --- | --- | --- |
| 1 | Which one of the following features of Java allows a program to simultaneously execute multiple tasks? | 1. Multithreading<br>2. Portability<br>3. Distributed<br>4. Garbage collection |
| 2 | Which feature of Java allows the same compiled bytecode to run on different operating systems where a compatible JVM is available | 1. Multithreading<br>2. Platform independence<br>3. File naming<br>4. Manual compilation |
| 3 | Which file is created after successfully compiling HelloWorld.java? | 1. HelloWorld.exe<br>2. HelloWorld.class<br>3. HelloWorld.txt<br>4. HelloWorld.git |
| 4 | A student installs Java on a Windows system. When the student runs java -version, the command works correctly. However, when the student runs javac -version, the command is not recognized. What is the most probable reason? | 1. Git is not installed on the system<br>2. Only the Java runtime is available, or the JDK bin folder is not added to PATH<br>3. The Java source file name is incorrect<br>4. Maven is not configured properly |
| 5 | Which tool is most suitable for quickly testing a Java expression without creating a full project? | 1. JVM<br>2. JShell<br>3. JRE<br>4. Git |
| 6 | Which one of the following options is the correct extension of a Java source file? | 1. .jav<br>2. .java<br>3. .JAVA<br>4. .class |
| 7 | Which component executes Java bytecode? | 1. JDK<br>2. JVM<br>3. Git<br>4. Maven |
| 8 | Which command is used to compile a Java source file from the command line? | 1. java<br>2. javac<br>3. git<br>4. jshell |
| 9 | What is the main purpose of JAVA_HOME? | 1. To store source code<br>2. To point to the JDK installation directory<br>3. To create a Git commit<br>4. To open an IDE |
| 10 | Which Git command saves a snapshot of staged changes? | 1. git push<br>2. git init<br>3. git commit<br>4. git compile |
| 11 | Which keyword is used to declare a constant value in Java? | 1. static<br>2. final<br>3. var<br>4. const |
| 12 | What is autoboxing in Java? | 1. Converting a class into an object<br>2. Converting a primitive value into a wrapper object automatically<br>3. Converting bytecode into machine code<br>4. Converting a string into a package |
| 13 | Which operator is used to check whether two values are equal in Java? | 1. =<br>2. ==<br>3. !=<br>4. <= |
| 14 | Which Scanner method is commonly used to read a complete line of text? | 1. nextInt()<br>2. nextDouble()<br>3. nextLine()<br>4. nextBoolean() |
| 15 | What happens when the double value 89.75 is cast to int? | 1. It becomes 90<br>2. It becomes 89<br>3. It causes a compiler error always<br>4. It becomes 89.75 |
| 16 | Which operator combines two boolean conditions and requires both to be true? | 1. \|\|<br>2. &&<br>3. !<br>4. % |
| 17 | Which part of a switch statement runs when no case value matches? | 1. break<br>2. default<br>3. continue<br>4. return |
| 18 | Which loop is guaranteed to execute its body at least once? | 1. for<br>2. while<br>3. do...while<br>4. switch |
| 19 | Which combination is commonly used to build a simple console menu? | 1. for loop and class loader<br>2. do...while loop and switch statement<br>3. JVM and JRE<br>4. wrapper class and bytecode verifier |
| 20 | Which of the following is a valid Java keyword? | 1. studentName<br>2. public<br>3. variable<br>4. main |
| 21 | Which naming convention is commonly used for Java variable names? | 1. pascalCase<br>2. camelCase<br>3. UPPER_SNAKE_CASE<br>4. kebab-case |
| 22 | Which wrapper class corresponds to the primitive type int? | 1. Double<br>2. Integer<br>3. Boolean<br>4. Character |
| 23 | What is unboxing? | 1. Converting a wrapper object to primitive value<br>2. Converting bytecode to source code<br>3. Converting class to package<br>4. Converting operator to operand |
| 24 | Which operator is used to find the remainder after division? | 1. +<br>2. /<br>3. %<br>4. && |
| 25 | Which construct is suitable for choosing between two alternatives based on a condition? | 1. if...else<br>2. class<br>3. package<br>4. import |
| 26 | Which method should usually be used to compare String content? | 1. ==<br>2. equals()<br>3. compareKeyword()<br>4. matchString() |
| 27 | What is a nested loop? | 1. A loop placed inside another loop<br>2. A class placed inside a variable<br>3. A method without return type<br>4. A package inside a keyword |
| 28 | A program stores marks in int[] marks = 72, 38, 81, 67. Which expression correctly checks whether the second subject needs improvement? | 1. marks[2] < 40<br>2. marks[1] < 40<br>3. marks.length < 40<br>4. marks[4] < 40 |
| 29 | In int[][] marks = {{60, 70}, {80, 90}}, which value is returned by marks[1][0]? | 1. 60<br>2. 70<br>3. 80<br>4. 90 |
| 30 | A marks array is sorted using Arrays.sort(marks). Which statement is reliable after sorting in ascending order? | 1. marks[0] stores the highest mark<br>2. marks[marks.length] stores the highest mark<br>3. marks[marks.length - 1] stores the highest mark<br>4. The original order is preserved |
| 31 | A user enters "cse" as a department value. Which expression is most suitable for checking whether it represents CSE regardless of spaces and case? | 1. department == "CSE"<br>2. department.trim().equalsIgnoreCase("CSE")<br>3. department.length() == 3<br>4. department.contains("c") |
| 32 | A program builds a report by appending 20 lines of text inside a loop. Which class is usually the better choice for this operation in a simple console program? | 1. String<br>2. StringBuilder<br>3. Integer<br>4. LocalDate |
| 33 | A developer needs to store a formatted JSON message that spans several lines. Which Java feature keeps the message most readable in source code? | 1. char<br>2. Text block<br>3. boolean<br>4. StringBuffer capacity |
| 34 | A portal receives attendance as the text value "82.5"from a form. Which method should be used before comparing it with 75.0? | 1. Integer.parseInt("82.5")<br>2. Double.parseDouble("82.5")<br>3. Boolean.parseBoolean("82.5")<br>4. Math.round("82.5") |
| 35 | A report must display 2026-07-15 as 15-Jul-2026. Which formatter pattern is most suitable? | 1. yyyy-MM-dd<br>2. dd-MMM-yyyy<br>3. MM/dd/yyyy<br>4. HH:mm:ss |
| 36 | Which one of the following is a valid one-dimensional array declaration? | 1. int marks = new int[5];<br>2. int[] marks = new int[5];<br>3. array marks = int[5];<br>4. int marks[] = 5; |
| 37 | What is the valid index range for an array with length 4? | 1. 1 to 4<br>2. 0 to 4<br>3. 0 to 3<br>4. 1 to 3 |
| 38 | Which utility method sorts an int array in ascending order? | 1. Arrays.display()<br>2. Arrays.sort()<br>3. Arrays.length()<br>4. Arrays.parse() |
| 39 | Which String method is most suitable for removing leading and trailing spaces? | 1. remove()<br>2. trim()<br>3. delete()<br>4. clear() |
| 40 | Why is StringBuilder commonly used for repeated text construction? | 1. It stores only numbers.<br>2. It is mutable and supports repeated append operations.<br>3. It automatically validates email addresses.<br>4. It replaces all arrays. |
| 41 | Which feature is suitable for writing multi-line SQL or JSON text in Java source code? | 1. Wrapper class<br>2. Text block<br>3. LocalTime<br>4. Two-dimensional array |
| 42 | Which class stores a date without storing a time? | 1. LocalDate<br>2. LocalTime<br>3. LocalDateTime<br>4. DateTimeFormatter |
| 43 | Which formatter pattern displays a date such as 15-Jul-2026? | 1. yyyy/MM/dd<br>2. dd−MMM−yyyy<br>3. HH:mm<br>4. MM−yyyy−dd |
| 44 | Which method can check whether a String matches a regex pattern? | 1. equals()<br>2. matches()<br>3. format()<br>4. append() |
| 45 | A developer creates two Student objects from the same Student class. Which statement best explains why changing the name in one object does not change the name in the other object? | 1. Both objects share the same field values permanently.<br>2. Each object has its own copy of instance fields.<br>3. The class creates only one object at runtime.<br>4. The main method prevents object data from changing. |
| 46 | A class has three constructors: one with no parameter, one with two String parameters, and one with two String parameters plus one int parameter. What concept is demonstrated? | 1. Method overriding<br>2. Constructor overloading<br>3. Polymorphic reference only<br>4. Package importing |
| 47 | A StudentAccount class declares attendancePercentage as private and updates it only through setAttendancePercentage(). What is the strongest reason for this design? | 1. It makes the program shorter. changed.<br>2. It prevents any object from being created.<br>3. It allows validation before the value is<br>4. It removes the need for constructors. |
| 48 | A class in package eduserve.app must read a private field from a class in package eduserve.model. Which design is most appropriate? | 1. Change the private field to public.<br>2. Use a public getter method provided by the model class.<br>3. Remove the package declaration.<br>4. Use the new keyword inside the field name. |
| 49 | A ReportPrinter class has printReport(), printReport(String type), and printReport(String type, int semester). Which concept is shown, and why? | 1. Overriding, because the methods are in different classes.<br>2. Overloading, because the same method name is used with different parameter lists.<br>3. Encapsulation, because all methods must be private.<br>4. Abstraction, because the class cannot be instantiated. |
| 50 | A loop calls showDashboard() on an array of PortalMember references. The output differs for student, faculty, and admin objects. What makes this possible? | 1. The same reference type points to objects whose overridden methods run at runtime.<br>2. Every object must have exactly the same field values.<br>3. The compiler removes all subclasses.<br>4. The array sorts the objects before calling the method. |
| 51 | A validation interface contains validate(), a default method printValidationStatus(), a static method ruleInformation(), and a private helper method. Which call is valid from another class? | 1. Validatable.formatMessage(true)<br>2. Validatable.ruleInformation()<br>3. Validatable.validate()<br>4. StudentRegistration.ruleInformation() |
| 52 | A portal has many unrelated classes such as StudentRegistration, FeePayment, and CourseEnrollment. Each must provide a validate() method, but they do not share common fields. Which design is most suitable? | 1. Put all classes in one large class.<br>2. Create a Validatable interface and let each class implement it.<br>3. Use only private fields and no methods.<br>4. Create objects without defining any class. |
| 53 | Which statement best describes a class in Java? | 1. A fixed-size group of values<br>2. A blueprint for creating objects<br>3. A keyword used only for loops<br>4. A package folder only |
| 54 | Which operator is used to create an object? | 1. this<br>2. super<br>3. new<br>4. extends |
| 55 | Which constructor receives values during object creation? | 1. Default constructor<br>2. Parameterized constructor<br>3. Private field<br>4. Static import |
| 56 | Why is ‘this’ used in a constructor? | 1. To refer to the current object<br>2. To delete an object<br>3. To stop inheritance<br>4. To create a package |
| 57 | Which access modifier restricts access to the same class only? | 1. public<br>2. protected<br>3. private<br>4. default |
| 58 | Which keyword is used to inherit from a class? | 1. implements<br>2. extends<br>3. package<br>4. import |
| 59 | What is method overriding? | 1. Same method name with different parameter lists in the same class<br>2. Redefining a superclass method in a subclass<br>3. Creating a constructor without parameters<br>4. Importing a class from another package |
| 60 | Which concept allows a superclass reference to call subclass overridden methods at runtime? | 1. Encapsulation<br>2. Polymorphism<br>3. Parsing<br>4. Localization |
| 61 | Which Java type can contain abstract methods and default methods? | 1. Interface<br>2. int array<br>3. local variable<br>4. package statement |
| 62 | Which statement about an abstract class is correct? | 1. It can be instantiated directly<br>2. It cannot contain fields<br>3. It can define common behavior and abstract methods<br>4. It must always be final |
| 63 | A portal request status must be one of NEW, UNDER_REVIEW, APPROVED, or REJECTED. Which design is most suitable? | 1. Store the status as any String value<br>2. Use an enum named ServiceStatus<br>3. Use a double value<br>4. Store every status in a separate class. |
| 64 | A service method must return registration number, student name, average marks, and status as one stable result object. Which Java feature gives the most concise design? | 1. An enum only<br>2. A record<br>3. A local variable only<br>4. A package statement |
| 65 | A portal design should allow only LoginRequest, PaymentRequest, and ReportRequest to extend PortalRequest. Which design best communicates this restriction? | 1. Make PortalRequest a sealed class with permitted subclasses<br>2. Use only public fields<br>3. Use one String variable for every request<br>4. Remove all subclasses |
| 66 | An Object variable may contain a StudentSummary record. The code must check the type and then read the record values. Which expression is most suitable? | 1. value instanceof StudentSummary summary<br>2. value == StudentSummary<br>3. StudentSummary instanceof value<br>4. new instanceof StudentSummary |
| 67 | A switch expression processes a sealed request hierarchy containing LoginRequest, PaymentRequest, and ReportRequest. Why is this design safer than checking many unrelated String values? | 1. The compiler can reason about the permitted request types<br>2. Strings are always faster than objects<br>3. Records cannot be used with switch<br>4. The switch automatically creates a database table |
| 68 | A PortalUser reference may point to a StudentUser object. Which approach safely calls a StudentUser-specific method? | 1. Cast without checking every time<br>2. Use instanceof pattern matching before calling the method<br>3. Convert the object into an int<br>4. Change the superclass into a record |
| 69 | A helper class needs direct access to the instance fields of StudentReport and is meaningful only for StudentReport objects. Which inner class type is most suitable? | 1. Regular inner class<br>2. Package declaration<br>3. Primitive cast<br>4. Module descriptor only |
| 70 | A project should expose eduserve.model to other modules but keep internal helper packages hidden. Which module declaration supports this design? | 1. exports eduserve.model;<br>2. requires eduserve.model;<br>3. private eduserve.model;<br>4. new eduserve.model; |
| 71 | Which Java feature is most suitable when a variable must store one value from a fixed set such as APPROVED, REJECTED, and UNDER_REVIEW? | 1. record<br>2. enum<br>3. module<br>4. local class |
| 72 | Which statement about a record is correct? | 1. A record is commonly used as an immutable data carrier<br>2. A record must always extend another class<br>3. A record allows direct reassignment of its components<br>4. A record cannot have accessor methods |
| 73 | What is the main purpose of a sealed class? | 1. To restrict which classes can extend it<br>2. To make every field public<br>3. To delete subclasses automatically<br>4. To replace all interfaces |
| 74 | Which expression uses pattern matching for instanceof correctly? | 1. value instanceof StudentSummary summary<br>2. StudentSummary instanceof value<br>3. value == instanceof StudentSummary<br>4. new StudentSummary instanceof value |
| 75 | In a switch using request patterns, what does each case usually represent? | 1. A possible request type or pattern<br>2. A database table name only<br>3. A package folder only<br>4. A loop counter |
| 76 | What does a record pattern help do? | 1. Match a record and extract its component values<br>2. Create a new module automatically<br>3. Convert all objects into strings<br>4. Make enum constants mutable |
| 77 | Which casting converts an int value into a double value without an explicit cast? | 1. Widening primitive casting<br>2. Downcasting without checking<br>3. Anonymous class casting<br>4. Module casting |
| 78 | Which inner class type is declared inside a method? | 1. Local class<br>2. Static nested class<br>3. Top-level public class<br>4. Sealed class |
| 79 | What is the purpose of module-info.java? | 1. To describe a module and its dependencies or exported packages<br>2. To store image captions<br>3. To create enum constants at runtime<br>4. To replace the main method |
| 80 | Which module directive makes a package available to other modules? | 1. exports<br>2. new<br>3. extends<br>4. sealed |
| 81 | A portal program converts a text value into an integer. The text contains letters instead of digits. Which statement best explains the result? | 1. The program may throw a NumberFormatException.<br>2. The JVM automatically changes the letters into zero.<br>3. The class becomes abstract at runtime.<br>4. The program automatically ignores the invalid value. |
| 82 | A finally block is used after a try-catch structure. Which statement is most accurate? | 1. It is mainly used for cleanup actions that should run after the try-catch flow.<br>2. It runs only when the program has no exception.<br>3. It replaces all catch blocks.<br>4. It changes checked exceptions into unchecked exceptions. |
| 83 | A portal has a rule that attendance below 75 percent should be reported as a specific validation failure. Which design communicates the rule most clearly? | 1. Create a custom InvalidAttendanceException.<br>2. Use a random double variable.<br>3. Ignore the failed rule.<br>4. Remove the method declaration. |
| 84 | A program reads a report using a BufferedReader. Which structure is most suitable when the reader should be closed automatically? | 1. try-with-resources statement<br>2. Only a switch<br>3. Only an enum<br>4. Only a record header |
| 85 | A service method may or may not find a student email address. Which return style clearly shows that the value may be absent? | 1. Optional<String><br>2. int<br>3. boolean only<br>4. void only |
| 86 | A method divides total marks by subject count. Which defensive check should be done before division? | 1. Check that subject count is greater than zero.<br>2. Convert the class into an interface.<br>3. Always catch Throwable.<br>4. Remove all validation rules. |
| 87 | A service method returns "Approved" when the average is at least 50. Which test expectation is most direct for average 78.8? | 1. assertEquals("Approved", decision)<br>2. assertThrows(IOException.class, ...)<br>3. Use only System.out.println()<br>4. Delete the test method |
| 88 | Which statement best describes an exception in Java? | 1. A normal loop counter<br>2. An abnormal condition that occurs during program execution<br>3. A package name<br>4. A fixed enum constant |
| 89 | Which block contains code that may cause an exception? | 1. try<br>2. catch<br>3. import<br>4. package |
| 90 | Which block is commonly used for cleanup code? | 1. finally<br>2. record<br>3. enum<br>4. module |
| 91 | Which keyword is used to manually raise an exception object? | 1. throw<br>2. throws<br>3. extends<br>4. exports |
| 92 | Which keyword declares that a method may pass an exception to its caller? | 1. throws<br>2. throw<br>3. new<br>4. case |
| 93 | Which design is best when attendance validation failure needs a domain-specific name? | 1. Create a custom exception<br>2. Use only public fields<br>3. Ignore invalid values<br>4. Convert the value into a module |
| 94 | What is the main benefit of try-with-resources? | 1. It automatically closes declared resources<br>2. It creates enum constants<br>3. It removes all checked exceptions<br>4. It replaces unit tests |
| 95 | Which class helps represent a value that may be present or absent? | 1. Optional<br>2. Scanner only<br>3. StringBuilder only<br>4. System |
| 96 | Which JUnit 5 assertion checks whether two values are equal? | 1. assertEquals<br>2. assertThrows<br>3. assertFalse only<br>4. assertPackage |
| 97 | Which JUnit 5 assertion checks whether code throws a specific exception? | 1. assertThrows<br>2. assertEquals<br>3. assertNull only<br>4. assertModule |
| 98 | A portal module must store registration numbers without duplicates and does not need to store the same number twice. Which collection type is the strongest choice? | 1. List<br>2. Set<br>3. Map value only<br>4. Primitive int variable |
| 99 | A report page must display course codes in alphabetical order while also preventing duplicates. Which implementation communicates this requirement most clearly? | 1. ArrayList<br>2. HashSet<br>3. TreeSet<br>4. LinkedList only |
| 100 | A validation method must remove invalid marks while traversing an ArrayList. Which approach is safer than removing elements directly inside a for-each loop? | 1. Use Iterator and its remove() method<br>2. Use only System.out.println()<br>3. Convert the list into a string<br>4. Use a random key in a map |
| 101 | A utility method must calculate the total of Integer, Double, or other numeric lists. Which parameter is most suitable? | 1. List<? extends Number><br>2. List<String><br>3. List<Object><br>4. int only |
| 102 | A method receives List<?> and prints each value as Object. What is the strongest reason this is acceptable? | 1. The method only reads values and does not need the exact element type<br>2. The method secretly changes every value into an enum<br>3. The wildcard disables all compiler checks<br>4. The list must always contain integers |
| 103 | A portal report uses average -> average >= 50.0 to decide whether a result is approved. What role does this lambda expression play? | 1. It represents a condition that can be passed and executed<br>2. It creates a database table<br>3. It disables generic checks<br>4. It replaces the Java compiler |
| 104 | A stream pipeline must keep only approved results and then display student names. Which operation should normally remove rejected results? | 1. filter()<br>2. map()<br>3. toString() only<br>4. new only |
| 105 | A stream searches for the first student with average below 50. No such student may exist. Which return type clearly represents this possibility? | 1. List<br>2. Set<br>3. Map<br>4. Queue only |
| 106 | Which collection is most suitable when duplicate course codes should not be stored? | 1. Set<br>2. List<br>3. StringBuilder<br>4. Scanner |
| 107 | Which interface stores key-value pairs? | 1. Map<br>2. Queue<br>3. List only<br>4. Iterator |
| 108 | Which implementation stores unique values in sorted order? | 1. TreeSet<br>2. HashSet<br>3. ArrayList<br>4. LinkedList only |
| 109 | Which approach is suitable for safely removing elements while traversing a collection? | 1. Iterator with remove()<br>2. Direct removal inside every for-each loop<br>3. Only print the collection<br>4. Use no loop |
| 110 | What is the main benefit of generics? | 1. They improve type safety at compile time<br>2. They remove all objects<br>3. They prevent methods from being created<br>4. They make every value a String |
| 111 | Which wildcard accepts a list of Number or any subclass of Number? | 1. List<? extends Number><br>2. List<String><br>3. List<int><br>4. List<void> |
| 112 | What is a functional interface? | 1. An interface with exactly one abstract method<br>2. A class with no methods<br>3. A map with duplicate keys<br>4. A package declaration |
| 113 | Which Stream operation keeps only values that match a condition? | 1. filter()<br>2. map()<br>3. sorted() only<br>4. reduce() only |
| 114 | Which Stream terminal operation may return Optional when a matching value may not exist? | 1. findFirst()<br>2. forEach()<br>3. toList()<br>4. println() |
| 115 | A portal program must write a processed report to a file and later read it again. Which design concern is most important? | 1. The file operation should handle missing paths and I/O failures.<br>2. The program should ignore all exceptions.<br>3. The report should be stored only in a local variable.<br>4. The class name should be changed after every write. |
| 116 | A portal module must read student names and course codes from a text report. Which stream type communicates the requirement most clearly? | 1. Character stream<br>2. Only byte stream<br>3. Thread lifecycle state<br>4. Synchronized counter |
| 117 | A program writes many result lines into a text file. Which choice best supports efficient text writing and line separation? | 1. BufferedWriter with newLine()<br>2. Only System.out.println()<br>3. A random thread name<br>4. A record without fields |
| 118 | A report file should be created inside a folder only after the folder is available. Which NIO.2 method is most suitable for preparing the folder? | 1. Files.createDirectories()<br>2. Thread.sleep()<br>3. ObjectInputStream only<br>4. Iterator.remove() |
| 119 | A portal team wants to store objects directly in a binary form. Which point should be considered before using serialization? | 1. Serialized data depends on class structure and should be handled carefully.<br>2. Serialization always converts objects into SQL tables.<br>3. Deserialization never needs validation.<br>4. Serialization removes the need for file handling. |
| 120 | A portal task is represented as a Runnable and passed to a Thread. Which statement best describes the Runnable? | 1. It defines the work that the thread will execute.<br>2. It stores only database passwords.<br>3. It is the same as a file path.<br>4. It prevents all concurrency. |
| 121 | A portal application must run several independent report tasks without manually creating a Thread for each task. Which feature is the strongest choice? | 1. ExecutorService<br>2. Only StringBuilder<br>3. Only a private field declaration.<br>4. Only a package |
| 122 | Two related tasks must load student profile and fee status together. If one task fails, the related operation should be handled as one unit. Which design idea best fits this requirement? | 1. Structured concurrency awareness<br>2. Ignoring task failure<br>3. Using only a local variable<br>4. Deleting the executor result |
| 123 | Which API represents the location of a file or folder in modern Java file handling? | 1. Path<br>2. Thread<br>3. Runnable<br>4. HashSet |
| 124 | Which class is suitable for reading text line by line from a file? | 1. BufferedReader<br>2. ObjectOutputStream only<br>3. Thread<br>4. ExecutorService only |
| 125 | Which stream type is most suitable for reading raw binary data? | 1. Byte stream only<br>2. Character stream<br>3. for−each loop<br>4. Optional |
| 126 | Which method writes a line separator when using BufferedWriter? | 1. newLine()<br>2. join()<br>3. submit()<br>4. serialize() |
| 127 | Which interface allows an object to be written using Java object serialization? | 1. Serializable<br>2. Runnable only<br>3. Map only<br>4. Predicate only |
| 128 | Which method creates a new thread of execution? | 1. start()<br>2. run() only without start<br>3. readLine()<br>4. toList() |
| 129 | Which keyword is commonly used to protect a method that updates shared mutable data? | 1. synchronized<br>2. extends only<br>3. exports<br>4. record |
| 130 | Which Java feature manages submitted tasks using a pool or executor? | 1. ExecutorService<br>2. StringReader only<br>3. Path.of()<br>4. TreeSet |
| 131 | Which executor method creates a virtual thread for each submitted task? | 1. Executors.newVirtualThreadPerTaskExecutor()<br>2. Executors.newFixedThreadPool() only<br>3. Files.readString()<br>4. ObjectInputStream.readObject() |

---

> 备注：原 PDF 为 12 页，第 1、2 页部分题目带原卷题号（如 `2. Which component...`），已统一去号重排。
> 本文件由 `scripts/parse_java_mcq.py` 生成，源数据 `/tmp/java_mcq_clean.json`。
