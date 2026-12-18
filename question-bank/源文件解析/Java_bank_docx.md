# Java 考试题库与答案（docx）解析

- 源文件：`java/Java-题库与答案(1).docx`（528 段落 · 9 章）
- 来源：石河子大学 · 课程题库（教师题库 + 平台卷合编，已去重）
- 结构：教师题库 + 09.28 平台卷合编，去重后 129 题
- 题数：129 题（单选 126 · 判断 3 · 填空 0 · 简答 0）
- 答案：全部带答案（单选为字母+选项原文；判断 True/False；填空为答案词；简答为参考答案）

---

## 01   Java 环境与开发工具

**001** Which one of the following features of Java allows a program to simultaneously execute multiple tasks?

- 选项：A. Multithreading<br>B. Portability<br>C. Distributed<br>D. Garbage collection
- 答案：A   Multithreading
- 来源：教师题 1

**002** Which feature of Java allows the same compiled bytecode to run on different operating systems where a compatible JVM is available

- 选项：A. Multithreading<br>B. Platform independence<br>C. File naming<br>D. Manual compilation
- 答案：B   Platform independence
- 来源：教师题 2    /    09.28 平台题 12    /    Java Part 1 p.4–9

**003** Which file is created after successfully compiling HelloWorld.java?

- 选项：A. HelloWorld.exe<br>B. HelloWorld.class<br>C. HelloWorld.txt<br>D. HelloWorld.git
- 答案：B   HelloWorld.class
- 来源：教师题 3    /    09.28 平台题 11    /    Java Part 1 p.8

**004** A student installs Java on a Windows system. When the student runs java -version, the command works correctly. However, when the student runs javac -version, the command is not recognized. What is the most probable reason?

- 选项：A. Git is not installed on the system<br>B. Only the Java runtime is available, or the JDK bin folder is not added to PATH<br>C. The Java source file name is incorrect<br>D. Maven is not configured properly
- 答案：B   Only the Java runtime is available, or the JDK bin folder is not added to PATH
- 来源：教师题 4

**005** Which tool is most suitable for quickly testing a Java expression without creating a full project?

- 选项：A. JVM<br>B. JShell<br>C. JRE<br>D. Git
- 答案：B   JShell
- 来源：教师题 5    /    09.28 平台题 13

**006** Which one of the following options is the correct extension of a Java source file?

- 选项：A. .jav<br>B. .java<br>C. .JAVA<br>D. .class
- 答案：B   .java
- 来源：教师题 6    /    09.28 平台题 21

**007** Which component executes Java bytecode?

- 选项：A. JDK<br>B. JVM<br>C. Git<br>D. Maven
- 答案：B   JVM
- 来源：教师题 7    /    09.28 平台题 7    /    Java Part 1 p.7–9

**008** Which command is used to compile a Java source file from the command line?

- 选项：A. java<br>B. javac<br>C. git<br>D. jshell
- 答案：B   javac
- 来源：教师题 8    /    09.28 平台题 10    /    Java Part 1 p.8

**009** What is the main purpose of JAVA_HOME?

- 选项：A. To store source code<br>B. To point to the JDK installation directory<br>C. To create a Git commit<br>D. To open an IDE
- 答案：B   To point to the JDK installation directory
- 来源：教师题 9

**010** Which Git command saves a snapshot of staged changes?

- 选项：A. git push<br>B. git init<br>C. git commit<br>D. git compile
- 答案：C   git commit
- 来源：教师题 10

## 02   变量、运算符与流程控制

**011** Which keyword is used to declare a constant value in Java?

- 选项：A. static<br>B. final<br>C. var<br>D. const
- 答案：B   final
- 来源：教师题 11    /    第 2 章 p.12

**012** What is autoboxing in Java?

- 选项：A. Converting a class into an object<br>B. Converting a primitive value into a wrapper object automatically<br>C. Converting bytecode into machine code<br>D. Converting a string into a package
- 答案：B   Converting a primitive value into a wrapper object automatically
- 来源：教师题 12    /    09.28 平台题 8    /    第 2 章 p.15

**013** Which operator is used to check whether two values are equal in Java?

- 选项：A. =<br>B. ==<br>C. !=<br>D. <=
- 答案：B   ==
- 来源：教师题 13    /    09.28 平台题 9    /    第 2 章 p.18

**014** Which Scanner method is commonly used to read a complete line of text?

- 选项：A. nextInt()<br>B. nextDouble()<br>C. nextLine()<br>D. nextBoolean()
- 答案：C   nextLine()
- 来源：教师题 14    /    09.28 平台题 6    /    第 2 章 p.20

**015** What happens when the double value 89.75 is cast to int?

- 选项：A. It becomes 90<br>B. It becomes 89<br>C. It causes a compiler error always<br>D. It becomes 89.75
- 答案：B   It becomes 89
- 来源：教师题 15    /    09.28 平台题 4    /    第 2 章 p.23

**016** Which operator combines two boolean conditions and requires both to be true?

- 选项：A. \|\|<br>B. &&<br>C. !<br>D. %
- 答案：B   &&
- 来源：教师题 16    /    第 2 章 p.26

**017** Which part of a switch statement runs when no case value matches?

- 选项：A. break<br>B. default<br>C. continue<br>D. return
- 答案：B   default
- 来源：教师题 17    /    09.28 平台题 14    /    第 2 章 p.29

**018** Which loop is guaranteed to execute its body at least once?

- 选项：A. for<br>B. while<br>C. do...while<br>D. switch
- 答案：C   do...while
- 来源：教师题 18    /    09.28 平台题 3    /    第 2 章 p.32

**019** Which combination is commonly used to build a simple console menu?

- 选项：A. for loop and class loader<br>B. do...while loop and switch statement<br>C. JVM and JRE<br>D. wrapper class and bytecode verifier
- 答案：B   do...while loop and switch statement
- 来源：教师题 19    /    第 2 章 p.35

**020** Which of the following is a valid Java keyword?

- 选项：A. studentName<br>B. public<br>C. variable<br>D. main
- 答案：B   public
- 来源：教师题 20    /    第 2 章 p.7

**021** Which naming convention is commonly used for Java variable names?

- 选项：A. pascalCase<br>B. camelCase<br>C. UPPER_SNAKE_CASE<br>D. kebab-case
- 答案：B   camelCase
- 来源：教师题 21    /    第 2 章 p.8

**022** Which wrapper class corresponds to the primitive type int?

- 选项：A. Double<br>B. Integer<br>C. Boolean<br>D. Character
- 答案：B   Integer
- 来源：教师题 22    /    第 2 章 p.13

**023** What is unboxing?

- 选项：A. Converting a wrapper object to primitive value<br>B. Converting bytecode to source code<br>C. Converting class to package<br>D. Converting operator to operand
- 答案：A   Converting a wrapper object to primitive value
- 来源：教师题 23    /    第 2 章 p.14

**024** Which operator is used to find the remainder after division?

- 选项：A. +<br>B. /<br>C. %<br>D. &&
- 答案：C   %
- 来源：教师题 24    /    第 2 章 p.17

**025** Which construct is suitable for choosing between two alternatives based on a condition?

- 选项：A. if...else<br>B. class<br>C. package<br>D. import
- 答案：A   if...else
- 来源：教师题 25    /    第 2 章 p.25

**026** Which method should usually be used to compare String content?

- 选项：A. ==<br>B. equals()<br>C. compareKeyword()<br>D. matchString()
- 答案：B   equals()
- 来源：教师题 26    /    第 3 章 p.14

**027** What is a nested loop?

- 选项：A. A loop placed inside another loop<br>B. A class placed inside a variable<br>C. A method without return type<br>D. A package inside a keyword
- 答案：A   A loop placed inside another loop
- 来源：教师题 27    /    第 2 章 p.33

## 03   数组、字符串与工具类

**028** A program stores marks in int[] marks = {72, 38, 81, 67}. Which expression correctly checks whether the second subject needs improvement?

- 选项：A. marks[2] < 40<br>B. marks[1] < 40<br>C. marks.length < 40<br>D. marks[4] < 40
- 答案：B   marks[1] < 40
- 来源：教师题 28    /    第 3 章 p.7

**029** In int[][] marks = {{60, 70}, {80, 90}}, which value is returned by marks[1][0]?

- 选项：A. 60<br>B. 70<br>C. 80<br>D. 90
- 答案：C   80
- 来源：教师题 29    /    第 3 章 p.9

**030** A marks array is sorted using Arrays.sort(marks). Which statement is reliable after sorting in ascending order?

- 选项：A. marks[0] stores the highest mark<br>B. marks[marks.length] stores the highest mark<br>C. marks[marks.length - 1] stores the highest mark<br>D. The original order is preserved
- 答案：C   marks[marks.length - 1] stores the highest mark
- 来源：教师题 30    /    第 3 章 p.11

**031** A user enters "cse" as a department value. Which expression is most suitable for checking whether it represents CSE regardless of spaces and case?

- 选项：A. department == "CSE"<br>B. department.trim().equalsIgnoreCase("CSE")<br>C. department.length() == 3<br>D. department.contains("c")
- 答案：B   department.trim().equalsIgnoreCase("CSE")
- 来源：教师题 31    /    第 3 章 p.15

**032** A program builds a report by appending 20 lines of text inside a loop. Which class is usually the better choice for this operation in a simple console program?

- 选项：A. String<br>B. StringBuilder<br>C. Integer<br>D. LocalDate
- 答案：B   StringBuilder
- 来源：教师题 32    /    第 3 章 p.17

**033** A developer needs to store a formatted JSON message that spans several lines. Which Java feature keeps the message most readable in source code?

- 选项：A. char<br>B. Text block<br>C. boolean<br>D. StringBuffer capacity
- 答案：B   Text block
- 来源：教师题 33、41    /    第 3 章 p.19

**034** A portal receives attendance as the text value "82.5" from a form. Which method should be used before comparing it with 75.0?

- 选项：A. Integer.parseInt("82.5")<br>B. Double.parseDouble("82.5")<br>C. Boolean.parseBoolean("82.5")<br>D. Math.round("82.5")
- 答案：B   Double.parseDouble("82.5")
- 来源：教师题 34    /    第 3 章 p.23

**035** A report must display 2026-07-15 as 15-Jul-2026. Which formatter pattern is most suitable?

- 选项：A. yyyy-MM-dd<br>B. dd-MMM-yyyy<br>C. MM/dd/yyyy<br>D. HH:mm:ss
- 答案：B   dd-MMM-yyyy
- 来源：教师题 35、43    /    第 3 章 p.26

**036** Which one of the following is a valid one-dimensional array declaration?

- 选项：A. int marks = new int[5];<br>B. int[] marks = new int[5];<br>C. array marks = int[5];<br>D. int marks[] = 5;
- 答案：B   int[] marks = new int[5];
- 来源：教师题 36    /    第 3 章 p.6

**037** What is the valid index range for an array with length 4?

- 选项：A. 1 to 4<br>B. 0 to 4<br>C. 0 to 3<br>D. 1 to 3
- 答案：C   0 to 3
- 来源：教师题 37    /    第 3 章 p.6

**038** Which utility method sorts an int array in ascending order?

- 选项：A. Arrays.display()<br>B. Arrays.sort()<br>C. Arrays.length()<br>D. Arrays.parse()
- 答案：B   Arrays.sort()
- 来源：教师题 38    /    第 3 章 p.10

**039** Which String method is most suitable for removing leading and trailing spaces?

- 选项：A. remove()<br>B. trim()<br>C. delete()<br>D. clear()
- 答案：B   trim()
- 来源：教师题 39    /    第 3 章 p.14

**040** Why is StringBuilder commonly used for repeated text construction?

- 选项：A. It stores only numbers.<br>B. It is mutable and supports repeated append operations.<br>C. It automatically validates email addresses.<br>D. It replaces all arrays.
- 答案：B   It is mutable and supports repeated append operations.
- 来源：教师题 40    /    第 3 章 p.16

**041** Which class stores a date without storing a time?

- 选项：A. LocalDate<br>B. LocalTime<br>C. LocalDateTime<br>D. DateTimeFormatter
- 答案：A   LocalDate
- 来源：教师题 42    /    第 3 章 p.24

**042** Which method can check whether a String matches a regex pattern?

- 选项：A. equals()<br>B. matches()<br>C. format()<br>D. append()
- 答案：B   matches()
- 来源：教师题 44    /    第 3 章 p.27

## 04   面向对象编程

**043** A developer creates two Student objects from the same Student class. Which statement best explains why changing the name in one object does not change the name in the other object?

- 选项：A. Both objects share the same field values permanently.<br>B. Each object has its own copy of instance fields.<br>C. The class creates only one object at runtime.<br>D. The main method prevents object data from changing.
- 答案：B   Each object has its own copy of instance fields.
- 来源：教师题 45    /    第 4 章 p.5

**044** A class has three constructors: one with no parameter, one with two String parameters, and one with two String parameters plus one int parameter. What concept is demonstrated?

- 选项：A. Method overriding<br>B. Constructor overloading<br>C. Polymorphic reference only<br>D. Package importing
- 答案：B   Constructor overloading
- 来源：教师题 46    /    第 4 章 p.9

**045** A StudentAccount class declares attendancePercentage as private and updates it only through setAttendancePercentage(). What is the strongest reason for this design?

- 选项：A. It makes the program shorter.<br>B. It prevents any object from being created.<br>C. It allows validation before the value is changed.<br>D. It removes the need for constructors.
- 答案：C   It allows validation before the value is changed.
- 来源：教师题 47    /    第 4 章 p.13

**046** A class in package eduserve.app must read a private field from a class in package eduserve.model. Which design is most appropriate?

- 选项：A. Change the private field to public.<br>B. Use a public getter method provided by the model class.<br>C. Remove the package declaration.<br>D. Use the new keyword inside the field name.
- 答案：B   Use a public getter method provided by the model class.
- 来源：教师题 48    /    第 4 章 p.16

**047** A ReportPrinter class has printReport(), printReport(String type), and printReport(String type, int semester). Which concept is shown, and why?

- 选项：A. Overriding, because the methods are in different classes.<br>B. Overloading, because the same method name is used with different parameter lists.<br>C. Encapsulation, because all methods must be private.<br>D. Abstraction, because the class cannot be instantiated.
- 答案：B   Overloading, because the same method name is used with different parameter lists.
- 来源：教师题 49    /    第 4 章 p.20

**048** A loop calls showDashboard() on an array of PortalMember references. The output differs for student, faculty, and admin objects. What makes this possible?

- 选项：A. The same reference type points to objects whose overridden methods run at runtime.<br>B. Every object must have exactly the same field values.<br>C. The compiler removes all subclasses.<br>D. The array sorts the objects before calling the method.
- 答案：A   The same reference type points to objects whose overridden methods run at runtime.
- 来源：教师题 50    /    第 4 章 p.22

**049** A validation interface contains validate(), a default method printValidationStatus(), a static method ruleInformation(), and a private helper method. Which call is valid from another class?

- 选项：A. Validatable.formatMessage(true)<br>B. Validatable.ruleInformation()<br>C. Validatable.validate()<br>D. StudentRegistration.ruleInformation()
- 答案：B   Validatable.ruleInformation()
- 来源：教师题 51    /    第 4 章 p.26

**050** A portal has many unrelated classes such as StudentRegistration, FeePayment, and CourseEnrollment. Each must provide a validate() method, but they do not share common fields. Which design is most suitable?

- 选项：A. Put all classes in one large class.<br>B. Create a Validatable interface and let each class implement it.<br>C. Use only private fields and no methods.<br>D. Create objects without defining any class.
- 答案：B   Create a Validatable interface and let each class implement it.
- 来源：教师题 52    /    第 4 章 p.28

**051** Which statement best describes a class in Java?

- 选项：A. A fixed-size group of values<br>B. A blueprint for creating objects<br>C. A keyword used only for loops<br>D. A package folder only
- 答案：B   A blueprint for creating objects
- 来源：教师题 53    /    第 4 章 p.4

**052** Which operator is used to create an object?

- 选项：A. this<br>B. super<br>C. new<br>D. extends
- 答案：C   new
- 来源：教师题 54    /    第 4 章 p.7

**053** Which constructor receives values during object creation?

- 选项：A. Default constructor<br>B. Parameterized constructor<br>C. Private field<br>D. Static import
- 答案：B   Parameterized constructor
- 来源：教师题 55    /    第 4 章 p.8

**054** Why is ‘this’ used in a constructor?

- 选项：A. To refer to the current object<br>B. To delete an object<br>C. To stop inheritance<br>D. To create a package
- 答案：A   To refer to the current object
- 来源：教师题 56    /    第 4 章 p.10

**055** Which access modifier restricts access to the same class only?

- 选项：A. public<br>B. protected<br>C. private<br>D. default
- 答案：C   private
- 来源：教师题 57    /    第 4 章 p.15

**056** Which keyword is used to inherit from a class?

- 选项：A. implements<br>B. extends<br>C. package<br>D. import
- 答案：B   extends
- 来源：教师题 58    /    第 4 章 p.18

**057** What is method overriding?

- 选项：A. Same method name with different parameter lists in the same class<br>B. Redefining a superclass method in a subclass<br>C. Creating a constructor without parameters<br>D. Importing a class from another package
- 答案：B   Redefining a superclass method in a subclass
- 来源：教师题 59    /    第 4 章 p.19

**058** Which concept allows a superclass reference to call subclass overridden methods at runtime?

- 选项：A. Encapsulation<br>B. Polymorphism<br>C. Parsing<br>D. Localization
- 答案：B   Polymorphism
- 来源：教师题 60    /    第 4 章 p.21

**059** Which Java type can contain abstract methods and default methods?

- 选项：A. Interface<br>B. int array<br>C. local variable<br>D. package statement
- 答案：A   Interface
- 来源：教师题 61    /    第 4 章 p.25

**060** Which statement about an abstract class is correct?

- 选项：A. It can be instantiated directly<br>B. It cannot contain fields<br>C. It can define common behavior and abstract methods<br>D. It must always be final
- 答案：C   It can define common behavior and abstract methods
- 来源：教师题 62    /    第 4 章 p.24

## 05   现代 Java 语言特性

**061** A portal request status must be one of NEW, UNDER_REVIEW, APPROVED, or REJECTED. Which design is most suitable?

- 选项：A. Store the status as any String value<br>B. Use an enum named ServiceStatus<br>C. Use a double value<br>D. Store every status in a separate class.
- 答案：B   Use an enum named ServiceStatus
- 来源：教师题 63、71    /    第 5 章 p.7

**062** A service method must return registration number, student name, average marks, and status as one stable result object. Which Java feature gives the most concise design?

- 选项：A. An enum only<br>B. A record<br>C. A local variable only<br>D. A package statement
- 答案：B   A record
- 来源：教师题 64    /    第 5 章 p.9

**063** A portal design should allow only LoginRequest, PaymentRequest, and ReportRequest to extend PortalRequest. Which design best communicates this restriction?

- 选项：A. Make PortalRequest a sealed class with permitted subclasses<br>B. Use only public fields<br>C. Use one String variable for every request<br>D. Remove all subclasses
- 答案：A   Make PortalRequest a sealed class with permitted subclasses
- 来源：教师题 65    /    第 5 章 p.12

**064** An Object variable may contain a StudentSummary record. The code must check the type and then read the record values. Which expression is most suitable?

- 选项：A. value instanceof StudentSummary summary<br>B. value == StudentSummary<br>C. StudentSummary instanceof value<br>D. new instanceof StudentSummary
- 答案：A   value instanceof StudentSummary summary
- 来源：教师题 66、74    /    第 5 章 p.14

**065** A switch expression processes a sealed request hierarchy containing LoginRequest, PaymentRequest, and ReportRequest. Why is this design safer than checking many unrelated String values?

- 选项：A. The compiler can reason about the permitted request types<br>B. Strings are always faster than objects<br>C. Records cannot be used with switch<br>D. The switch automatically creates a database table
- 答案：A   The compiler can reason about the permitted request types
- 来源：教师题 67    /    第 5 章 p.16

**066** A PortalUser reference may point to a StudentUser object. Which approach safely calls a StudentUser-specific method?

- 选项：A. Cast without checking every time<br>B. Use instanceof pattern matching before calling the method<br>C. Convert the object into an int<br>D. Change the superclass into a record
- 答案：B   Use instanceof pattern matching before calling the method
- 来源：教师题 68    /    第 5 章 p.20

**067** A helper class needs direct access to the instance fields of StudentReport and is meaningful only for StudentReport objects. Which inner class type is most suitable?

- 选项：A. Regular inner class<br>B. Package declaration<br>C. Primitive cast<br>D. Module descriptor only
- 答案：A   Regular inner class
- 来源：教师题 69    /    第 5 章 p.22

**068** A project should expose eduserve.model to other modules but keep internal helper packages hidden. Which module declaration supports this design?

- 选项：A. exports eduserve.model;<br>B. requires eduserve.model;<br>C. private eduserve.model;<br>D. new eduserve.model;
- 答案：A   exports eduserve.model;
- 来源：教师题 70    /    第 5 章 p.25

**069** Which statement about a record is correct?

- 选项：A. A record is commonly used as an immutable data carrier<br>B. A record must always extend another class<br>C. A record allows direct reassignment of its components<br>D. A record cannot have accessor methods
- 答案：A   A record is commonly used as an immutable data carrier
- 来源：教师题 72

**070** What is the main purpose of a sealed class?

- 选项：A. To restrict which classes can extend it<br>B. To make every field public<br>C. To delete subclasses automatically<br>D. To replace all interfaces
- 答案：A   To restrict which classes can extend it
- 来源：教师题 73

**071** In a switch using request patterns, what does each case usually represent?

- 选项：A. A possible request type or pattern<br>B. A database table name only<br>C. A package folder only<br>D. A loop counter
- 答案：A   A possible request type or pattern
- 来源：教师题 75

**072** What does a record pattern help do?

- 选项：A. Match a record and extract its component values<br>B. Create a new module automatically<br>C. Convert all objects into strings<br>D. Make enum constants mutable
- 答案：A   Match a record and extract its component values
- 来源：教师题 76

**073** Which casting converts an int value into a double value without an explicit cast?

- 选项：A. Widening primitive casting<br>B. Downcasting without checking<br>C. Anonymous class casting<br>D. Module casting
- 答案：A   Widening primitive casting
- 来源：教师题 77

**074** Which inner class type is declared inside a method?

- 选项：A. Local class<br>B. Static nested class<br>C. Top-level public class<br>D. Sealed class
- 答案：A   Local class
- 来源：教师题 78

**075** What is the purpose of module-info.java?

- 选项：A. To describe a module and its dependencies or exported packages<br>B. To store image captions<br>C. To create enum constants at runtime<br>D. To replace the main method
- 答案：A   To describe a module and its dependencies or exported packages
- 来源：教师题 79

**076** Which module directive makes a package available to other modules?

- 选项：A. exports<br>B. new<br>C. extends<br>D. sealed
- 答案：A   exports
- 来源：教师题 80

## 06   异常处理与单元测试

**077** A portal program converts a text value into an integer. The text contains letters instead of digits. Which statement best explains the result?

- 选项：A. The program may throw a NumberFormatException.<br>B. The JVM automatically changes the letters into zero.<br>C. The class becomes abstract at runtime.<br>D. The program automatically ignores the invalid value.
- 答案：A   The program may throw a NumberFormatException.
- 来源：教师题 81    /    第 6 章 p.6

**078** A finally block is used after a try-catch structure. Which statement is most accurate?

- 选项：A. It is mainly used for cleanup actions that should run after the try-catch flow.<br>B. It runs only when the program has no exception.<br>C. It replaces all catch blocks.<br>D. It changes checked exceptions into unchecked exceptions.
- 答案：A   It is mainly used for cleanup actions that should run after the try-catch flow.
- 来源：教师题 82    /    第 6 章 p.10

**079** A portal has a rule that attendance below 75 percent should be reported as a specific validation failure. Which design communicates the rule most clearly?

- 选项：A. Create a custom InvalidAttendanceException.<br>B. Use a random double variable.<br>C. Ignore the failed rule.<br>D. Remove the method declaration.
- 答案：A   Create a custom InvalidAttendanceException.
- 来源：教师题 83、93    /    第 6 章 p.13

**080** A program reads a report using a BufferedReader. Which structure is most suitable when the reader should be closed automatically?

- 选项：A. try-with-resources<br>B. Only a switch statement<br>C. Only an enum<br>D. Only a record header
- 答案：A   try-with-resources
- 来源：教师题 84    /    第 6 章 p.15

**081** A service method may or may not find a student email address. Which return style clearly shows that the value may be absent?

- 选项：A. Optional<String><br>B. int<br>C. boolean only<br>D. void only
- 答案：A   Optional<String>
- 来源：教师题 85    /    第 6 章 p.18

**082** A method divides total marks by subject count. Which defensive check should be done before division?

- 选项：A. Check that subject count is greater than zero.<br>B. Convert the class into an interface.<br>C. Always catch Throwable.<br>D. Remove all validation rules.
- 答案：A   Check that subject count is greater than zero.
- 来源：教师题 86    /    第 6 章 p.20

**083** A service method returns "Approved" when the average is at least 50. Which test expectation is most direct for average 78.8?

- 选项：A. assertEquals("Approved", decision)<br>B. assertThrows(IOException.class, ...)<br>C. Use only System.out.println()<br>D. Delete the test method
- 答案：A   assertEquals("Approved", decision)
- 来源：教师题 87    /    第 6 章 p.25

**084** Which statement best describes an exception in Java?

- 选项：A. A normal loop counter<br>B. An abnormal condition that occurs during program execution<br>C. A package name<br>D. A fixed enum constant
- 答案：B   An abnormal condition that occurs during program execution
- 来源：教师题 88

**085** Which block contains code that may cause an exception?

- 选项：A. try<br>B. catch<br>C. import<br>D. package
- 答案：A   try
- 来源：教师题 89

**086** Which block is commonly used for cleanup code?

- 选项：A. finally<br>B. record<br>C. enum<br>D. module
- 答案：A   finally
- 来源：教师题 90

**087** Which keyword is used to manually raise an exception object?

- 选项：A. throw<br>B. throws<br>C. extends<br>D. exports
- 答案：A   throw
- 来源：教师题 91

**088** Which keyword declares that a method may pass an exception to its caller?

- 选项：A. throws<br>B. throw<br>C. new<br>D. case
- 答案：A   throws
- 来源：教师题 92

**089** What is the main benefit of try-with-resources?

- 选项：A. It automatically closes declared resources<br>B. It creates enum constants<br>C. It removes all checked exceptions<br>D. It replaces unit tests
- 答案：A   It automatically closes declared resources
- 来源：教师题 94

**090** Which class helps represent a value that may be present or absent?

- 选项：A. Optional<br>B. Scanner only<br>C. StringBuilder only<br>D. System
- 答案：A   Optional
- 来源：教师题 95

**091** Which JUnit 5 assertion checks whether two values are equal?

- 选项：A. assertEquals<br>B. assertThrows<br>C. assertFalse only<br>D. assertPackage
- 答案：A   assertEquals
- 来源：教师题 96

**092** Which JUnit 5 assertion checks whether code throws a specific exception?

- 选项：A. assertThrows<br>B. assertEquals<br>C. assertNull only<br>D. assertModule
- 答案：A   assertThrows
- 来源：教师题 97

## 07   集合、泛型与函数式编程

**093** A portal module must store registration numbers without duplicates and does not need to store the same number twice. Which collection type is the strongest choice?

- 选项：A. List<br>B. Set<br>C. Map value only<br>D. Primitive int variable
- 答案：B   Set
- 来源：教师题 98、107    /    集合与泛型 p.5

**094** A report page must display course codes in alphabetical order while also preventing duplicates. Which implementation communicates this requirement most clearly?

- 选项：A. ArrayList<br>B. HashSet<br>C. TreeSet<br>D. LinkedList only
- 答案：C   TreeSet
- 来源：教师题 99、109    /    集合与泛型 p.8

**095** A validation method must remove invalid marks while traversing an ArrayList. Which approach is safer than removing elements directly inside a for-each loop?

- 选项：A. Use Iterator and its remove() method<br>B. Use only System.out.println()<br>C. Convert the list into a string<br>D. Use a random key in a map
- 答案：A   Use Iterator and its remove() method
- 来源：教师题 100、110    /    集合与泛型 p.10

**096** A utility method must calculate the total of Integer, Double, or other numeric lists. Which parameter is most suitable?

- 选项：A. List<? extends Number><br>B. List<String><br>C. List<Object><br>D. int only
- 答案：A   List<? extends Number>
- 来源：教师题 101、112    /    集合与泛型 p.13

**097** A method receives List<?> and prints each value as Object. What is the strongest reason this is acceptable?

- 选项：A. The method only reads values and does not need the exact element type<br>B. The method secretly changes every value into an enum<br>C. The wildcard disables all compiler checks<br>D. The list must always contain integers
- 答案：A   The method only reads values and does not need the exact element type
- 来源：教师题 102    /    集合与泛型 p.15

**098** A portal report uses average -> average >= 50.0 to decide whether a result is approved. What role does this lambda expression play?

- 选项：A. It represents a condition that can be passed and executed<br>B. It creates a database table<br>C. It disables generic checks<br>D. It replaces the Java compiler
- 答案：A   It represents a condition that can be passed and executed
- 来源：教师题 103    /    集合与泛型 p.19

**099** A stream pipeline must keep only approved results and then display student names. Which operation should normally remove rejected results?

- 选项：A. filter()<br>B. map()<br>C. toString() only<br>D. new only
- 答案：A   filter()
- 来源：教师题 104、114    /    集合与泛型 p.21

**100** A stream searches for the first student with average below 50. No such student may exist. Which return type clearly represents this possibility?

- 选项：A. Optional<StudentResult><br>B. int only<br>C. void only<br>D. HashMap with no key
- 答案：A   Optional<StudentResult>
- 来源：教师题 105    /    集合与泛型 p.23

**101** Which interface is most suitable for storing ordered elements and allowing duplicates?

- 选项：A. List<br>B. Set<br>C. Map<br>D. Queue only
- 答案：A   List
- 来源：教师题 106

**102** Which interface stores key-value pairs?

- 选项：A. Map<br>B. Queue<br>C. List only<br>D. Iterator
- 答案：A   Map
- 来源：教师题 108

**103** What is the main benefit of generics?

- 选项：A. They improve type safety at compile time<br>B. They remove all objects<br>C. They prevent methods from being created<br>D. They make every value a String
- 答案：A   They improve type safety at compile time
- 来源：教师题 111

**104** What is a functional interface?

- 选项：A. An interface with exactly one abstract method<br>B. A class with no methods<br>C. A map with duplicate keys<br>D. A package declaration
- 答案：A   An interface with exactly one abstract method
- 来源：教师题 113

**105** Which Stream terminal operation may return Optional when a matching value may not exist?

- 选项：A. findFirst()<br>B. forEach()<br>C. toList()<br>D. println()
- 答案：A   findFirst()
- 来源：教师题 115

## 08   文件、线程与并发

**106** A portal program must write a processed report to a file and later read it again. Which design concern is most important?

- 选项：A. The file operation should handle missing paths and I/O failures.<br>B. The program should ignore all exceptions.<br>C. The report should be stored only in a local variable.<br>D. The class name should be changed after every write.
- 答案：A   The file operation should handle missing paths and I/O failures.
- 来源：教师题 116    /    所附课件未含本章

**107** A portal module must read student names and course codes from a text report. Which stream type communicates the requirement most clearly?

- 选项：A. Character stream<br>B. Only byte stream<br>C. Thread lifecycle state<br>D. Synchronized counter
- 答案：A   Character stream
- 来源：教师题 117    /    所附课件未含本章

**108** A program writes many result lines into a text file. Which choice best supports efficient text writing and line separation?

- 选项：A. BufferedWriter with newLine()<br>B. Only System.out.println()<br>C. A random thread name<br>D. A record without fields
- 答案：A   BufferedWriter with newLine()
- 来源：教师题 118    /    所附课件未含本章

**109** A report file should be created inside a folder only after the folder is available. Which NIO.2 method is most suitable for preparing the folder?

- 选项：A. Files.createDirectories()<br>B. Thread.sleep()<br>C. ObjectInputStream only<br>D. Iterator.remove()
- 答案：A   Files.createDirectories()
- 来源：教师题 119    /    所附课件未含本章

**110** A portal team wants to store objects directly in a binary form. Which point should be considered before using serialization?

- 选项：A. Serialized data depends on class structure and should be handled carefully.<br>B. Serialization always converts objects into SQL tables.<br>C. Deserialization never needs validation.<br>D. Serialization removes the need for file handling.
- 答案：A   Serialized data depends on class structure and should be handled carefully.
- 来源：教师题 120    /    所附课件未含本章

**111** A portal task is represented as a Runnable and passed to a Thread. Which statement best describes the Runnable?

- 选项：A. It defines the work that the thread will execute.<br>B. It stores only database passwords.<br>C. It is the same as a file path.<br>D. It prevents all concurrency.
- 答案：A   It defines the work that the thread will execute.
- 来源：教师题 121    /    所附课件未含本章

**112** A portal application must run several independent report tasks without manually creating a Thread for each task. Which feature is the strongest choice?

- 选项：A. ExecutorService<br>B. Only StringBuilder<br>C. Only a private field<br>D. Only a package declaration.
- 答案：A   ExecutorService
- 来源：教师题 122、131    /    所附课件未含本章

**113** Two related tasks must load student profile and fee status together. If one task fails, the related operation should be handled as one unit. Which design idea best fits this requirement?

- 选项：A. Structured concurrency awareness<br>B. Ignoring task failure<br>C. Using only a local variable<br>D. Deleting the executor result
- 答案：A   Structured concurrency awareness
- 来源：教师题 123    /    所附课件未含本章

**114** Which API represents the location of a file or folder in modern Java file handling?

- 选项：A. Path<br>B. Thread<br>C. Runnable<br>D. HashSet
- 答案：A   Path
- 来源：教师题 124    /    所附课件未含本章

**115** Which class is suitable for reading text line by line from a file?

- 选项：A. BufferedReader<br>B. ObjectOutputStream only<br>C. Thread<br>D. ExecutorService only
- 答案：A   BufferedReader
- 来源：教师题 125    /    所附课件未含本章

**116** Which stream type is most suitable for reading raw binary data?

- 选项：A. Byte stream<br>B. Character stream only<br>C. for−each loop<br>D. Optional
- 答案：A   Byte stream
- 来源：教师题 126    /    所附课件未含本章

**117** Which method writes a line separator when using BufferedWriter?

- 选项：A. newLine()<br>B. join()<br>C. submit()<br>D. serialize()
- 答案：A   newLine()
- 来源：教师题 127    /    所附课件未含本章

**118** Which interface allows an object to be written using Java object serialization?

- 选项：A. Serializable<br>B. Runnable only<br>C. Map only<br>D. Predicate only
- 答案：A   Serializable
- 来源：教师题 128    /    所附课件未含本章

**119** Which method creates a new thread of execution?

- 选项：A. start()<br>B. run() only without start<br>C. readLine()<br>D. toList()
- 答案：A   start()
- 来源：教师题 129    /    所附课件未含本章

**120** Which keyword is commonly used to protect a method that updates shared mutable data?

- 选项：A. synchronized<br>B. extends only<br>C. exports<br>D. record
- 答案：A   synchronized
- 来源：教师题 130    /    所附课件未含本章

**121** Which executor method creates a virtual thread for each submitted task?

- 选项：A. Executors.newVirtualThreadPerTaskExecutor()<br>B. Executors.newFixedThreadPool() only<br>C. Files.readString()<br>D. ObjectInputStream.readObject()
- 答案：A   Executors.newVirtualThreadPerTaskExecutor()
- 来源：教师题 132    /    所附课件未含本章

## 09   9 月平台补充题

**122** An IDE simplifies development, but it does not replace the Java compiler or JVM.

- 答案：True
- 来源：09.28 平台题 2

**123** Which among the following JVM process automatically removes unused objects from heap memory?

- 选项：A. Heap Memory<br>B. Stack Memory<br>C. Garbage Collector<br>D. JVM
- 答案：C   Garbage Collector
- 来源：09.28 平台题 5

**124** The JVM is a runtime environment, not a text editor or source-code compiler. It executes bytecode after the Java compiler has created the .class file.

- 答案：True
- 来源：09.28 平台题 15    /    Java Part 1 p.7–9

**125** A Java project folder initialized using git init which is tracked by Git. Which term among the following suits this condition?

- 选项：A. Repository<br>B. Remote<br>C. Commit<br>D. Push
- 答案：A   Repository
- 来源：09.28 平台题 16

**126** A reserved word, also called keyword, has a predefined meaning in the Java language. Which among the following is correct?

- 选项：A. int<br>B. variable<br>C. constant<br>D. method
- 答案：A   int
- 来源：09.28 平台题 17    /    第 2 章 p.7

**127** Which one of the following is a valid Java identifier?

- 选项：A. 2studentName<br>B. student-name<br>C. studentName<br>D. class
- 答案：C   studentName
- 来源：09.28 平台题 18    /    第 2 章 p.8

**128** A variable declared with final must be assigned only once. After assignment, Java does not allow the program to change its value.

- 答案：True
- 来源：09.28 平台题 19    /    第 2 章 p.11

**129** In Java, ______ is commonly used to display output on the console and the ______ class can be used to read input from the keyboard.

- 选项：A. System.out.println(), Scanner<br>B. System.out.display(), Reader<br>C. Both A and B<br>D. None of the above
- 答案：A   System.out.println(), Scanner
- 来源：09.28 平台题 20    /    第 2 章 p.19–21

---

> 本文件由 `scripts/parse_docx_bank.py` 解析 `java/Java-题库与答案(1).docx` 生成。
