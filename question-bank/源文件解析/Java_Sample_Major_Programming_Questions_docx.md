# SAMPLE MAJOR JAVA PROGRAMMING QUESTIONS（DOCX）解析

- 源文件：`java/Sample Major Java Programming Questions for practice.docx`
- 来源：Sample Major Java Programming Questions for Exam Review（教师综合练习题；docx 作者 Enock Nagelli）
- 题型：综合编程项目题（OOP + 异常处理 + 集合框架），共 **5 题**，全部带完整参考代码
- 覆盖：抽象类 / 继承 / 多态 / 封装、自定义异常、try-catch、ArrayList / HashMap / TreeSet / LinkedList / Queue、Comparator、Stream 排序、putIfAbsent、Collections.sort
- 代码校验：5 段参考代码全部通过 `javac` 编译
- 备注：编程大题示例，非客观题，**未并入 `刷题.html`**；每个项目都是一份可直接运行的完整答案，适合当论述/长答题的代码范本。

> 由 `scripts/parse_sample_java_docx.py` 从原 docx 自动生成；原 docx 未改动。

## 题目清单

1. Online Shopping Cart System（`ShoppingApp`，225 行）
2. University Student Tracker（`StudentTracker`，59 行）
3. Student Course Enrollment System（`CourseEnrollmentSystem`，152 行）
4. Library Management System（`LibraryApp`，169 行）
5. Employee Payment Management（`EmployeePaymentManager`，56 行）

---

## 1. Online Shopping Cart System

**Problem Statement**

Design a single console-based Java program for an Online Shopping Cart System that demonstrates OOPs concepts and the Java Collection Framework.

**Requirements**

OOPs: Create an abstract class Product with:
- Private fields: id, name, price
- Constructor, getters
- Abstract method getCategory()
- Overridden toString()
- Create two subclasses:
- Electronics (extra field: warrantyMonths)
- Clothing (extra field: size)
- Create a custom exception ProductNotFoundException.
- Create a Cart class that uses a Map<String, Integer> (HashMap) to store productId → quantity.

Collections: Create a Shop class that:
- Uses a List<Product> (ArrayList) to store the product catalog.
- Uses a Map<String, Product> (HashMap) for fast product lookup by ID.
- Uses a Set<String> (TreeSet) to store unique product categories.
- Uses a Queue<Product> (LinkedList) as a recently viewed history (FIFO, max size 5).

Provides methods:
- addProduct(Product p) — rejects duplicate IDs
- viewProduct(String id) — throws ProductNotFoundException; adds to recently viewed queue
- addToCart(Cart cart, String id, int qty) — throws exception if product missing or qty ≤ 0
- checkout(Cart cart) — calculates total, prints bill, clears cart
- displayCatalog() — displays products sorted by price (Comparator)
- displayCategories() — displays unique sorted categories
- displayRecentlyViewed() — displays last 5 viewed items

In main, demonstrate:
- Adding products (including a duplicate)
- Viewing products (trigger the queue)
- Adding to cart (including error cases)

Checkout
- Displaying catalog, categories, and recently viewed items

**Reference Implementation**

```java
import java.util.*;

// ---------- Custom Exception ----------
class ProductNotFoundException extends Exception {
    public ProductNotFoundException(String msg) {
        super(msg);
    }
}

// ---------- Abstract Class (Abstraction + Encapsulation) ----------
abstract class Product {
    private final String id;
    private final String name;
    private final double price;

    public Product(String id, String name, double price) {
        this.id = id;
        this.name = name;
        this.price = price;
    }

    public String getId()   { return id; }
    public String getName() { return name; }
    public double getPrice(){ return price; }

    public abstract String getCategory();   // Polymorphism

    @Override
    public String toString() {
        return String.format("[%s] %s (ID=%s) - Rs.%.2f",
                getCategory(), name, id, price);
    }
}

// ---------- Subclasses (Inheritance) ----------
class Electronics extends Product {
    private final int warrantyMonths;

    public Electronics(String id, String name, double price, int warrantyMonths) {
        super(id, name, price);
        this.warrantyMonths = warrantyMonths;
    }

    @Override
    public String getCategory() { return "Electronics"; }

    @Override
    public String toString() {
        return super.toString() + " | Warranty: " + warrantyMonths + " months";
    }
}

class Clothing extends Product {
    private final String size;

    public Clothing(String id, String name, double price, String size) {
        super(id, name, price);
        this.size = size;
    }

    @Override
    public String getCategory() { return "Clothing"; }

    @Override
    public String toString() {
        return super.toString() + " | Size: " + size;
    }
}

// ---------- Cart (Collections: Map) ----------
class Cart {
    private final Map<String, Integer> items = new HashMap<>();

    public void add(String productId, int qty) {
        items.merge(productId, qty, Integer::sum);
    }

    public Map<String, Integer> getItems() { return items; }

    public void clear() { items.clear(); }

    public boolean isEmpty() { return items.isEmpty(); }
}

// ---------- Shop (Collections: List, Map, Set, Queue) ----------
class Shop {
    private final List<Product> catalog = new ArrayList<>();
    private final Map<String, Product> index = new HashMap<>();
    private final Set<String> categories = new TreeSet<>();
    private final Queue<Product> recentlyViewed = new LinkedList<>();
    private static final int RECENT_LIMIT = 5;

    // Add product (reject duplicates)
    public void addProduct(Product p) {
        if (index.containsKey(p.getId())) {
            System.out.println("Skipped duplicate product ID: " + p.getId());
            return;
        }
        catalog.add(p);
        index.put(p.getId(), p);
        categories.add(p.getCategory());
        System.out.println("Added: " + p);
    }

    // View product (adds to recent queue)
    public void viewProduct(String id) throws ProductNotFoundException {
        Product p = index.get(id);
        if (p == null) throw new ProductNotFoundException("No product with ID " + id);

        System.out.println("Viewed: " + p);
        recentlyViewed.add(p);
        if (recentlyViewed.size() > RECENT_LIMIT) {
            recentlyViewed.poll();   // keep only last 5
        }
    }

    // Add to cart
    public void addToCart(Cart cart, String id, int qty) throws ProductNotFoundException {
        Product p = index.get(id);
        if (p == null) throw new ProductNotFoundException("No product with ID " + id);
        if (qty <= 0) throw new IllegalArgumentException("Quantity must be > 0");

        cart.add(id, qty);
        System.out.println("Added to cart: " + p.getName() + " x" + qty);
    }

    // Checkout
    public void checkout(Cart cart) {
        if (cart.isEmpty()) {
            System.out.println("Cart is empty. Nothing to checkout.");
            return;
        }
        System.out.println("\n------ BILL ------");
        double total = 0;
        for (Map.Entry<String, Integer> e : cart.getItems().entrySet()) {
            Product p = index.get(e.getKey());
            double line = p.getPrice() * e.getValue();
            total += line;
            System.out.printf("%-20s x%-2d  Rs.%8.2f%n",  p.getName(), e.getValue(), line);
        }
        System.out.printf("TOTAL: Rs.%.2f%n", total);
        System.out.println("------------------");
        cart.clear();
    }

    // Display catalog sorted by price
    public void displayCatalog() {
        System.out.println("\n--- Catalog (sorted by price) ---");
        List<Product> sorted = new ArrayList<>(catalog);
        sorted.sort(Comparator.comparingDouble(Product::getPrice));
        for (Product p : sorted) System.out.println(p);
    }

    // Display unique sorted categories
    public void displayCategories() {
        System.out.println("\n--- Categories (unique, sorted) ---");
        System.out.println(categories);
    }

    // Display recently viewed
    public void displayRecentlyViewed() {
        System.out.println("\n--- Recently Viewed (last 5) ---");
        if (recentlyViewed.isEmpty()) {
            System.out.println("(none)");
            return;
        }
        for (Product p : recentlyViewed) System.out.println(p.getName());
    }
}

// ---------- Main ----------
public class ShoppingApp {
    public static void main(String[] args) {
        Shop shop = new Shop();
        Cart cart = new Cart();

        // Add products
        shop.addProduct(new Electronics("E1", "Laptop", 55000, 24));
        shop.addProduct(new Electronics("E2", "Phone", 25000, 12));
        shop.addProduct(new Clothing("C1", "T-Shirt", 499, "M"));
        shop.addProduct(new Clothing("C2", "Jeans", 1299, "32"));
        shop.addProduct(new Electronics("E1", "Duplicate Laptop", 50000, 12)); // duplicate

        // View products (fills recent queue)
        try {
            shop.viewProduct("E1");
            shop.viewProduct("C1");
            shop.viewProduct("E2");
            shop.viewProduct("C2");
            shop.viewProduct("E1");
            shop.viewProduct("E2");  // 6th view → oldest drops
        } catch (ProductNotFoundException e) {
            System.out.println("Error: " + e.getMessage());
        }

        // Add to cart
        try {
            shop.addToCart(cart, "E1", 1);
            shop.addToCart(cart, "C1", 3);
            shop.addToCart(cart, "E2", 2);
        } catch (ProductNotFoundException | IllegalArgumentException e) {
            System.out.println("Error: " + e.getMessage());
        }

        // Error cases
        try {
            shop.addToCart(cart, "X9", 1);          // not found
        } catch (ProductNotFoundException | IllegalArgumentException e) {
            System.out.println("Error: " + e.getMessage());
        }
        try {
            shop.addToCart(cart, "C2", 0);          // invalid qty
        } catch (ProductNotFoundException | IllegalArgumentException e) {
            System.out.println("Error: " + e.getMessage());
        }

        // Displays
        shop.displayCatalog();
        shop.displayCategories();
        shop.displayRecentlyViewed();

        // Checkout
        shop.checkout(cart);
    }
}
```

## 2. University Student Tracker

**Problem Statement**

Write a single console-based Java program called StudentTracker that tracks university students which demonstrates using OOPs, exception handling, and collections in a compact form.

**Requirements**

- Create a class Student with private fields: id, name, degree, cgpa (encapsulation), a constructor, getters, and an overridden toString().
- Create a custom exception StudentNotFoundException.
- In main, use a HashMap<Integer, Student> to store students.
- Provide a helper method find(Map<Integer, Student> map, int id) that throws StudentNotFoundException if the ID is missing.
- Demonstrate:
- Adding 4 students (reject duplicate IDs using putIfAbsent).
- Looking up an existing student (success).
- Looking up a missing student (catch the exception).
- Printing all students sorted by CGPA (descending) using Comparator.

**Reference Implementation**

```java
import java.util.*;

class StudentNotFoundException extends Exception {
    StudentNotFoundException(String m) { super(m); }
}

class Student {
    private final int id;
    private final String name;
    private final String degree;
    private final double cgpa;

    Student(int id, String name, String degree, double cgpa) {
        this.id = id;
        this.name = name;
        this.degree = degree;
        this.cgpa = cgpa;
    }
    public int getId()       { return id; }
    public String getName()  { return name; }
    public String getDegree(){ return degree; }
    public double getCgpa()  { return cgpa; }

    @Override
    public String toString() {
        return String.format("ID=%d, %-8s | %-18s | CGPA=%.2f", id, name, degree, cgpa);
    }
}

public class StudentTracker {

    static Student find(Map<Integer, Student> map, int id)
            throws StudentNotFoundException {
        Student g = map.get(id);
        if (g == null) throw new StudentNotFoundException("No student with ID " + id);
        return g;
    }

    public static void main(String[] args) {
        Map<Integer, Student> students = new HashMap<>();
        students.put(1, new Student (1, "Alice",   "B.Sc Computer Science", 3.85));
        students.put(2, new Student (2, "Bob",     "B.A Economics", 3.42));
        students.put(3, new Student (3, "Carol",   "B.Eng Mechanical", 3.91));
        students.put(4, new Student (4, "David",   "B.Sc Mathematics", 3.67));
        students.putIfAbsent(2, new Student (2, "Duplicate", "N/A", 0.0)); // ignored

        try {
            System.out.println("Found: " + find(students, 3));
            System.out.println("Found: " + find(students, 99)); // throws
        } catch (StudentNotFoundException e) {
            System.out.println("Error: " + e.getMessage());
        }

        System.out.println("\n--- Students sorted by CGPA (highest first) ---");
        students.values().stream()
                 .sorted(Comparator.comparingDouble(Student::getCgpa).reversed())
                 .forEach(System.out::println);
    }
}
```

## 3. Student Course Enrollment System

**Problem Statement**

Design a simple Student Course Enrollment System console application in Java that demonstrates the Java Collection Framework.

**Requirements**

- Use a List<String> (e.g., ArrayList) to store the list of available courses.
- Use a Set<String> (e.g., HashSet or TreeSet) to store the courses enrolled by each student (to avoid duplicates).
- Use a Map<String, Set<String>> (e.g., HashMap) to map student name → enrolled courses.
- Use a Queue<String> (e.g., LinkedList or ArrayDeque) as a waitlist for a course that is full (capacity = 3 students per course).
- Use Collections.sort() to display courses in alphabetical order.

**Functional Requirements**

Implement the following methods:
- addCourse(String course) — adds a course to the available courses list.
- enroll(String student, String course) — enrolls a student into a course:
- Throws IllegalArgumentException if the course does not exist.
- If the student is already enrolled in that course, print a message and skip.
- If the course has reached its capacity (3 students), add the student to the waitlist queue for that course.
- Otherwise, enroll the student.
- drop(String student, String course) — removes the student from the course:
- If a student is on the waitlist, promote the first waitlisted student automatically.
- displayEnrollments() — prints each student and their enrolled courses (sorted).
- displayWaitlist() — prints the waitlist for each course.
- displayCourses() — prints all available courses in sorted order.

In main, demonstrate:
- Adding courses
- Enrolling multiple students (including exceeding capacity to trigger the waitlist)
- Dropping a student (to trigger promotion from the waitlist)
- Displaying all data

**Reference Implementation**

```java
import java.util.*;

public class CourseEnrollmentSystem {

    // Collection Framework usage
    private final List<String> availableCourses = new ArrayList<>();
    private final Map<String, Set<String>> enrollments = new HashMap<>();
    private final Map<String, Queue<String>> waitlists = new HashMap<>();
    private static final int CAPACITY = 3;

    // 1. Add a course
    public void addCourse(String course) {
        if (!availableCourses.contains(course)) {
            availableCourses.add(course);
            waitlists.put(course, new LinkedList<>());
            System.out.println("Course added: " + course);
        } else {
            System.out.println("Course already exists: " + course);
        }
    }

    // Helper: count enrolled students in a course
    private int countEnrolled(String course) {
        int count = 0;
        for (Set<String> courses : enrollments.values()) {
            if (courses.contains(course)) count++;
        }
        return count;
    }

    // 2. Enroll a student
    public void enroll(String student, String course) {
        if (!availableCourses.contains(course)) {
            throw new IllegalArgumentException("Course does not exist: " + course);
        }

        Set<String> studentCourses = enrollments.getOrDefault(student, new TreeSet<>());

        if (studentCourses.contains(course)) {
            System.out.println(student + " is already enrolled in " + course);
            return;
        }

        if (countEnrolled(course) >= CAPACITY) {
            waitlists.get(course).add(student);
            System.out.println("Course full. " + student + " added to waitlist for " + course);
            return;
        }

        studentCourses.add(course);
        enrollments.put(student, studentCourses);
        System.out.println(student + " enrolled in " + course);
    }

    // 3. Drop a course
    public void drop(String student, String course) {
        Set<String> studentCourses = enrollments.get(student);

        if (studentCourses != null && studentCourses.remove(course)) {
            System.out.println(student + " dropped " + course);

            // Promote from waitlist
            Queue<String> waitlist = waitlists.get(course);
            if (waitlist != null && !waitlist.isEmpty()) {
                String promoted = waitlist.poll();
                enrollments.computeIfAbsent(promoted, k -> new TreeSet<>()).add(course);
                System.out.println("Promoted from waitlist: " + promoted + " enrolled in " + course);
            }

            if (studentCourses.isEmpty()) {
                enrollments.remove(student);
            }
        } else {
            System.out.println(student + " is not enrolled in " + course);
        }
    }

    // 4. Display enrollments
    public void displayEnrollments() {
        System.out.println("\n--- Student Enrollments ---");
        if (enrollments.isEmpty()) {
            System.out.println("No enrollments yet.");
            return;
        }
        // TreeMap for sorted student names
        Map<String, Set<String>> sorted = new TreeMap<>(enrollments);
        for (Map.Entry<String, Set<String>> entry : sorted.entrySet()) {
            System.out.println(entry.getKey() + " -> " + entry.getValue());
        }
    }

    // 5. Display waitlists
    public void displayWaitlist() {
        System.out.println("\n--- Waitlists ---");
        boolean any = false;
        for (Map.Entry<String, Queue<String>> entry : waitlists.entrySet()) {
            if (!entry.getValue().isEmpty()) {
                System.out.println(entry.getKey() + " -> " + entry.getValue());
                any = true;
            }
        }
        if (!any) System.out.println("No waitlists.");
    }

    // 6. Display courses sorted
    public void displayCourses() {
        System.out.println("\n--- Available Courses (sorted) ---");
        Collections.sort(availableCourses);   // Collections utility
        for (String c : availableCourses) {
            System.out.println(c + " (enrolled: " + countEnrolled(c) + "/" + CAPACITY + ")");
        }
    }

    // ---------- Main ----------
    public static void main(String[] args) {
        CourseEnrollmentSystem system = new CourseEnrollmentSystem();

        // Add courses
        system.addCourse("Java");
        system.addCourse("Python");
        system.addCourse("Data Structures");
        system.addCourse("Java"); // duplicate

        // Enroll (capacity = 3)
        system.enroll("Alice", "Java");
        system.enroll("Bob", "Java");
        system.enroll("Charlie", "Java");
        system.enroll("David", "Java");   // goes to waitlist
        system.enroll("Eve", "Java");     // goes to waitlist
        system.enroll("Alice", "Java");   // duplicate
        system.enroll("Alice", "Python");
        system.enroll("Bob", "Data Structures");

        // Non-existent course
        try {
            system.enroll("Frank", "C++");
        } catch (IllegalArgumentException e) {
            System.out.println("Error: " + e.getMessage());
        }

        system.displayEnrollments();
        system.displayWaitlist();
        system.displayCourses();

        // Drop to trigger promotion
        System.out.println("\n>> Dropping Bob from Java");
        system.drop("Bob", "Java");

        system.displayEnrollments();
        system.displayWaitlist();
    }
}
```

## 4. Library Management System

**Problem Statement**

Design a simple Library Management System console application in Java that demonstrates:
- OOPs concepts: Inheritance, Polymorphism, Encapsulation, Abstraction
- Exception Handling: Custom exceptions and try-catch blocks
- Collections: ArrayList, HashMap

**Requirements**

- Create an abstract class LibraryItem with:
- Private fields: id, title, isAvailable
- A constructor, getters/setters
- An abstract method getItemType()
- Create two subclasses:
- Book (additional field: author)
- Magazine (additional field: issueNumber)
- Create a custom exception ItemNotFoundException.
- Create a Library class that:
- Uses an ArrayList<LibraryItem> to store items
- Uses a HashMap<String, LibraryItem> to map id → item for quick lookup
- Has methods:
- addItem(LibraryItem item) — throws an exception if duplicate ID
- issueItem(String id) — throws ItemNotFoundException if not found, or an IllegalStateException if already issued
- returnItem(String id) — throws ItemNotFoundException if not found
- displayAllItems()
- In main, simulate:
- Adding a few books and magazines
- Issuing an item
- Trying to issue an unavailable item (catch the exception)
- Trying to issue a non-existent item (catch the exception)
- Returning the item
- Displaying all items

**Reference Implementation**

```java
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

// ---------- Custom Exception ----------
class ItemNotFoundException extends Exception {
    public ItemNotFoundException(String message) {
        super(message);
    }
}

// ---------- Abstract Base Class ----------
abstract class LibraryItem {
    private String id;
    private String title;
    private boolean available;

    public LibraryItem(String id, String title) {
        this.id = id;
        this.title = title;
        this.available = true;
    }

    public String getId() { return id; }
    public String getTitle() { return title; }
    public boolean isAvailable() { return available; }
    public void setAvailable(boolean available) { this.available = available; }

    // Abstract method – polymorphism
    public abstract String getItemType();
}

// ---------- Book Subclass ----------
class Book extends LibraryItem {
    private String author;

    public Book(String id, String title, String author) {
        super(id, title);
        this.author = author;
    }

    @Override
    public String getItemType() {
        return "Book";
    }

    @Override
    public String toString() {
        return String.format("[%s] ID=%s, Title='%s', Author='%s', Available=%b",
                getItemType(), getId(), getTitle(), author, isAvailable());
    }
}

// ---------- Magazine Subclass ----------
class Magazine extends LibraryItem {
    private int issueNumber;

    public Magazine(String id, String title, int issueNumber) {
        super(id, title);
        this.issueNumber = issueNumber;
    }

    @Override
    public String getItemType() {
        return "Magazine";
    }

    @Override
    public String toString() {
        return String.format("[%s] ID=%s, Title='%s', Issue=%d, Available=%b",
                getItemType(), getId(), getTitle(), issueNumber, isAvailable());
    }
}

// ---------- Library Class ----------
class Library {
    private final List<LibraryItem> items = new ArrayList<>();
    private final Map<String, LibraryItem> itemIndex = new HashMap<>();

    public void addItem(LibraryItem item) {
        if (itemIndex.containsKey(item.getId())) {
            throw new IllegalArgumentException("Duplicate ID: " + item.getId());
        }
        items.add(item);
        itemIndex.put(item.getId(), item);
        System.out.println("Added: " + item.getItemType() + " '" + item.getTitle() + "'");
    }

    public void issueItem(String id) throws ItemNotFoundException {
        LibraryItem item = itemIndex.get(id);
        if (item == null) {
            throw new ItemNotFoundException("No item found with ID: " + id);
        }
        if (!item.isAvailable()) {
            throw new IllegalStateException("Item '" + item.getTitle() + "' is already issued.");
        }
        item.setAvailable(false);
        System.out.println("Issued: " + item.getTitle());
    }

    public void returnItem(String id) throws ItemNotFoundException {
        LibraryItem item = itemIndex.get(id);
        if (item == null) {
            throw new ItemNotFoundException("No item found with ID: " + id);
        }
        item.setAvailable(true);
        System.out.println("Returned: " + item.getTitle());
    }

    public void displayAllItems() {
        System.out.println("\n--- Library Catalog ---");
        for (LibraryItem item : items) {
            System.out.println(item);
        }
        System.out.println("------------------------");
    }
}

// ---------- Main ----------
public class LibraryApp {
    public static void main(String[] args) {
        Library library = new Library();

        // Add items
        library.addItem(new Book("B1", "Effective Java", "Joshua Bloch"));
        library.addItem(new Book("B2", "Clean Code", "Robert C. Martin"));
        library.addItem(new Magazine("M1", "National Geographic", 202));
        library.addItem(new Magazine("M2", "TIME", 15));

        // Duplicate ID check
        try {
            library.addItem(new Book("B1", "Duplicate Book", "Someone"));
        } catch (IllegalArgumentException e) {
            System.out.println("Error: " + e.getMessage());
        }

        // Issue an item
        try {
            library.issueItem("B1");
        } catch (ItemNotFoundException | IllegalStateException e) {
            System.out.println("Error: " + e.getMessage());
        }

        // Try issuing the same item again
        try {
            library.issueItem("B1");
        } catch (ItemNotFoundException | IllegalStateException e) {
            System.out.println("Error: " + e.getMessage());
        }

        // Try issuing a non-existent item
        try {
            library.issueItem("X99");
        } catch (ItemNotFoundException | IllegalStateException e) {
            System.out.println("Error: " + e.getMessage());
        }

        // Return the item
        try {
            library.returnItem("B1");
        } catch (ItemNotFoundException e) {
            System.out.println("Error: " + e.getMessage());
        }

        // Display all
        library.displayAllItems();
    }
}
```

## 5. Employee Payment Management

**Problem Statement**

Write a single console-based Java program called EmployeePaymentManager that manages employees and demonstrates OOPs, exception handling, and collections in a compact form.

**Requirements**

- Create a class Employee with private fields id, name, salary (encapsulation), a constructor, getters, and an overridden toString().
- Create a custom exception EmployeeNotFoundException.
- In main, use a HashMap<Integer, Employee> to store employees.
- Provide a helper method find(Map<Integer, Employee> map, int id) that throws EmployeeNotFoundException if the ID is missing.
- Demonstrate:
- Adding 4 employees (reject duplicate IDs).
- Looking up an existing employee (success).
- Looking up a missing employee (catch the exception).
- Printing all employees sorted by salary using Comparator.

**Reference Implementation**

```java
import java.util.*;

class EmployeeNotFoundException extends Exception {
    EmployeeNotFoundException(String m) { super(m); }
}

class Employee {
    private final int id;
    private final String name;
    private final double salary;

    Employee(int id, String name, double salary) {
        this.id = id;
        this.name = name;
        this.salary = salary;
    }
    public int getId()       { return id; }
    public String getName()  { return name; }
    public double getSalary() { return salary; }

    @Override
    public String toString() {
        return String.format("ID=%d, Name=%s, Salary=%.2f", id, name, salary);
    }
}

public class EmployeePaymentManager {

    static Employee find(Map<Integer, Employee> map, int id)
            throws EmployeeNotFoundException {
        Employee e = map.get(id);
        if (e == null) throw new EmployeeNotFoundException("No employee with ID " + id);
        return e;
    }

    public static void main(String[] args) {
        Map<Integer, Employee> employees = new HashMap<>();
        employees.put(101, new Employee(101, "Alice", 55000));
        employees.put(102, new Employee(102, "Bob",   42000));
        employees.put(103, new Employee(103, "Carol", 67000));
        employees.put(104, new Employee(104, "David", 78000));
        employees.putIfAbsent(101, new Employee(101, "Duplicate", 0)); // ignored

        try {
            System.out.println("Found: " + find(employees, 102));
            System.out.println("Found: " + find(employees, 999)); // throws
        } catch (EmployeeNotFoundException e) {
            System.out.println("Error: " + e.getMessage());
        }

        System.out.println("\n--- Employees sorted by Payment ---");
        employees.values().stream()
                 .sorted(Comparator.comparingDouble(Employee::getSalary))
                 .forEach(System.out::println);
    }
}
```
