# SAMPLE JAVA PROGRAMMING QUESTIONS FOR PRACTICE（DOCX）解析

- 源文件：`java/Sample Java Programming Questions for practice.docx`
- 来源：Sample Java Programming Questions for practice（教师讲义；docx 作者 Enock Nagelli）
- 题型：基础编程题（写完整程序），共 **22 题**，全部带完整参考代码
- 覆盖：控制流（if / switch / for / while / do-while）、数组、方法、Scanner 输入、OOP（类与对象 / 封装 / 构造器 / 继承 / 多态 / 接口 / static）
- 代码校验：22 段参考代码全部通过 `javac` 编译
- 备注：编程示例题，非客观题，**未并入 `刷题.html`**；用于简答/论述题写代码时对照。

> 由 `scripts/parse_sample_java_docx.py` 从原 docx 自动生成；原 docx 未改动。

## 题目清单

1. Sum of Two Fixed Numbers (Simplest)
2. Sum of Numbers Entered by the User (Fixed Count)
3. Sum of Numbers from an Array (Method-Based)
4. Sum Until the User Enters 0 (while loop)
5. Even or Odd Checker
6. Grade Calculator
7. Multiplication Table using for Loop
8. Sum of Digits using while Loop
9. Menu-Driven Calculator using switch
10. Print 1 to 10 using do-while
11. Max and Min of Two Fixed Numbers
12. Max and Min of Numbers Entered by the User
13. Max and Min of an Array Using Methods
14. Max and Min Until the User Enters 0 (while loop)
15. Using Math.max() and Math.min() (Built-in Helpers)

### Section 2: Object-Oriented Programming (OOP)

16. Class and Object — Student Class
17. Encapsulation using Getters and Setters
18. Constructor — Rectangle Area
19. Inheritance — Animal Hierarchy
20. Polymorphism — Shape Area
21. Interface — Vehicle
22. Static Members — Counter

---

## 1. Sum of Two Fixed Numbers (Simplest)

**Problem:** Find the sum of two numbers hardcoded in the program.

```java
public class SumTwoNumbers {
    public static void main(String[] args) {
        int a = 10;
        int b = 20;
        int sum = a + b;

        System.out.println("First number: " + a);
        System.out.println("Second number: " + b);
        System.out.println("Sum = " + sum);
    }
}
```

## 2. Sum of Numbers Entered by the User (Fixed Count)

**Problem:** Ask the user how many numbers they want to add, then read each number and print the sum.

```java
import java.util.Scanner;

public class SumOfNumbers {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("How many numbers do you want to add? ");
        int count = sc.nextInt();

        int sum = 0;   // accumulator

        for (int i = 1; i <= count; i++) {
            System.out.print("Enter number " + i + ": ");
            int num = sc.nextInt();
            sum += num;   // sum = sum + num
        }

        System.out.println("Sum of the given numbers = " + sum);

        sc.close();
    }
}
```

## 3. Sum of Numbers from an Array (Method-Based)

**Problem:** Given an array of numbers, write a reusable method to return their sum.

```java
public class SumOfArray {

    static int calculateSum(int[] numbers) {         // Method to calculate the sum of an array
        int sum = 0;
        for (int i = 0; i < numbers.length; i++) {
            sum += numbers[i];
        }
        return sum;
    }

    public static void main(String[] args) {
        int[] data = {5, 10, 15, 20, 25};

        int total = calculateSum(data);

        System.out.print("Numbers: ");
        for (int n : data) {
            System.out.print(n + " ");
        }
        System.out.println();
        System.out.println("Sum = " + total);
    }
}
```

## 4. Sum Until the User Enters 0 (while loop)

**Problem:** Keep adding numbers entered by the user until they enter 0 to stop.

```java
import java.util.Scanner;

public class SumUntilZero {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int sum = 0;

        System.out.println("Enter numbers (enter 0 to stop):");

        while (true) {
            int num = sc.nextInt();
            if (num == 0) {
                break;            // exit the loop
            }
            sum += num;
        }

        System.out.println("Total sum = " + sum);
        sc.close();
    }
}
```

## 5. Even or Odd Checker

**Problem:** Write a Java program to check whether a number entered by the user is even or odd using an if-else statement.

```java
import java.util.Scanner;

public class EvenOddChecker {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter a number: ");
        int num = sc.nextInt();

        if (num % 2 == 0) {
            System.out.println(num + " is even.");
        } else {
            System.out.println(num + " is odd.");
        }
        sc.close();
    }
}
```

## 6. Grade Calculator

**Problem:** Write a program that takes a student's marks and prints the grade using if-else-if:

- 90–100 → A
- 75–89 → B
- 60–74 → C
- 40–59 → D
- Below 40 → Fail

```java
import java.util.Scanner;

public class GradeCalculator {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter marks (0-100): ");
        int marks = sc.nextInt();

        if (marks < 0 || marks > 100) {
            System.out.println("Invalid marks!");
        } else if (marks >= 90) {
            System.out.println("Grade: A");
        } else if (marks >= 75) {
            System.out.println("Grade: B");
        } else if (marks >= 60) {
            System.out.println("Grade: C");
        } else if (marks >= 40) {
            System.out.println("Grade: D");
        } else {
            System.out.println("Grade: Fail");
        }
        sc.close();
    }
}
```

## 7. Multiplication Table using for Loop

**Problem:** Print the multiplication table of a number using a for loop.

```java
import java.util.Scanner;

public class MultiplicationTable {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter a number: ");
        int n = sc.nextInt();

        for (int i = 1; i <= 10; i++) {
            System.out.println(n + " x " + i + " = " + (n * i));
        }
        sc.close();
    }
}
```

## 8. Sum of Digits using while Loop

**Problem:** Write a program to find the sum of digits of a number using a while loop.

```java
import java.util.Scanner;

public class SumOfDigits {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter a number: ");
        int num = sc.nextInt();
        int sum = 0;

        while (num > 0) {
            sum += num % 10;   // take last digit
            num /= 10;         // remove last digit
        }
        System.out.println("Sum of digits = " + sum);
        sc.close();
    }
}
```

## 9. Menu-Driven Calculator using switch

**Problem:** Create a simple calculator using a switch statement that supports +, -, *, and /.

```java
import java.util.Scanner;

public class SimpleCalculator {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter first number: ");
        double a = sc.nextDouble();
        System.out.print("Enter second number: ");
        double b = sc.nextDouble();
        System.out.print("Enter operator (+, -, *, /): ");
        char op = sc.next().charAt(0);

        switch (op) {
            case '+': System.out.println("Result = " + (a + b)); break;
            case '-': System.out.println("Result = " + (a - b)); break;
            case '*': System.out.println("Result = " + (a * b)); break;
            case '/':
                if (b == 0) System.out.println("Cannot divide by zero!");
                else System.out.println("Result = " + (a / b));
                break;
            default: System.out.println("Invalid operator!");
        }
        sc.close();
    }
}
```

## 10. Print 1 to 10 using do-while

**Problem:** Print numbers from 1 to 10 using a do-while loop. Also explain why do-while always executes at least once.

```java
public class DoWhileDemo {
    public static void main(String[] args) {
        int i = 1;
        do {
            System.out.println(i);
            i++;
        } while (i <= 10);
    }
}
```

## 11. Max and Min of Two Fixed Numbers

**Problem:** Find the maximum and minimum of two hardcoded numbers.

```java
public class MaxMinTwoNumbers {
    public static void main(String[] args) {
        int a = 25;
        int b = 10;

        int max = (a > b) ? a : b;   // ternary operator
        int min = (a < b) ? a : b;

        System.out.println("Numbers: " + a + ", " + b);
        System.out.println("Maximum = " + max);
        System.out.println("Minimum = " + min);
    }
}
```

## 12. Max and Min of Numbers Entered by the User

**Problem:** Ask the user how many numbers to enter, then find the maximum and minimum using a for loop.

```java
import java.util.Scanner;

public class MaxMinOfNumbers {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("How many numbers? ");
        int count = sc.nextInt();

        System.out.print("Enter number 1: ");
        int first = sc.nextInt();

        int max = first;// Initialize max and min with the first number
        int min = first;

        for (int i = 2; i <= count; i++) {
            System.out.print("Enter number " + i + ": ");
            int num = sc.nextInt();

            if (num > max) {
                max = num;   // new maximum found
            }
            if (num < min) {
                min = num;   // new minimum found
            }
        }

        System.out.println("Maximum = " + max);
        System.out.println("Minimum = " + min);

        sc.close();
    }
}
```

## 13. Max and Min of an Array Using Methods

**Problem:** Given an array of integers, write reusable methods to return the maximum and minimum.

```java
public class MaxMinArray {

    static int findMax(int[] numbers) {
        int max = numbers[0];             // start with first element
        for (int i = 1; i < numbers.length; i++) {
            if (numbers[i] > max) {
                max = numbers[i];
            }
        }
        return max;
    }

    static int findMin(int[] numbers) {
        int min = numbers[0];
        for (int i = 1; i < numbers.length; i++) {
            if (numbers[i] < min) {
                min = numbers[i];
            }
        }
        return min;
    }

    public static void main(String[] args) {
        int[] data = {34, -12, 89, 5, 67, 0, -45};

        System.out.print("Numbers: ");
        for (int n : data) {
            System.out.print(n + " ");
        }
        System.out.println();

        System.out.println("Maximum = " + findMax(data));
        System.out.println("Minimum = " + findMin(data));
    }
}
```

## 14. Max and Min Until the User Enters 0 (while loop)

**Problem:** Keep reading numbers until the user enters 0 (stop signal) and report the max and min.

```java
import java.util.Scanner;

public class MaxMinUntilZero {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter numbers (enter 0 to stop):");
        int num = sc.nextInt();

        if (num == 0) {
            System.out.println("No numbers entered.");
            sc.close();
            return;
        }

        int max = num;
        int min = num;

        while (num != 0) {
            num = sc.nextInt();
            if (num == 0) break;       // stop signal, do not compare

            if (num > max) max = num;
            if (num < min) min = num;
        }

        System.out.println("Maximum = " + max);
        System.out.println("Minimum = " + min);

        sc.close();
    }
}
```

## 15. Using Math.max() and Math.min() (Built-in Helpers)

**Problem:** Use Java's built-in methods instead of manual comparisons.

```java
public class MaxMinBuiltIn {
    public static void main(String[] args) {
        int[] data = {34, -12, 89, 5, 67, 0, -45};

        int max = data[0];
        int min = data[0];

        for (int i = 1; i < data.length; i++) {
            max = Math.max(max, data[i]);
            min = Math.min(min, data[i]);
        }

        System.out.println("Maximum = " + max);
        System.out.println("Minimum = " + min);
    }
}
```

## Section 2: Object-Oriented Programming (OOP)

## 16. Class and Object — Student Class

**Problem:** Create a Student class with name and marks. Create an object and display its details.

```java
class Student {
    String name;
    int marks;

    void display() {
        System.out.println("Name: " + name + ", Marks: " + marks);
    }
}

public class StudentDemo {
    public static void main(String[] args) {
        Student s1 = new Student();
        s1.name = "Alice";
        s1.marks = 85;
        s1.display();
    }
}
```

## 17. Encapsulation using Getters and Setters

**Problem:** Create a BankAccount class with a private balance field and public methods to deposit and withdraw safely.

```java
class BankAccount {
    private double balance;

    public void deposit(double amount) {
        if (amount > 0) balance += amount;
    }

    public void withdraw(double amount) {
        if (amount > 0 && amount <= balance) balance -= amount;
        else System.out.println("Insufficient balance!");
    }

    public double getBalance() {
        return balance;
    }
}

public class BankDemo {
    public static void main(String[] args) {
        BankAccount acc = new BankAccount();
        acc.deposit(1000);
        acc.withdraw(300);
        System.out.println("Balance: " + acc.getBalance());
    }
}
```

## 18. Constructor — Rectangle Area

**Problem:** Create a Rectangle class with a parameterized constructor that calculates area and perimeter.

```java
class Rectangle {
    double length, width;

    Rectangle(double length, double width) {
        this.length = length;
        this.width = width;
    }

    double area() { return length * width; }
    double perimeter() { return 2 * (length + width); }
}

public class RectangleDemo {
    public static void main(String[] args) {
        Rectangle r = new Rectangle(5, 3);
        System.out.println("Area: " + r.area());
        System.out.println("Perimeter: " + r.perimeter());
    }
}
```

## 19. Inheritance — Animal Hierarchy

**Problem:** Create a base class Animal with a method sound(). Create subclasses Dog and Cat that override it.

```java
class Animal {
    void sound() { System.out.println("Some generic sound"); }
}

class Dog extends Animal {
    @Override
    void sound() { System.out.println("Dog says: Woof!"); }
}

class Cat extends Animal {
    @Override
    void sound() { System.out.println("Cat says: Meow!"); }
}

public class AnimalDemo {
    public static void main(String[] args) {
        Animal a = new Animal();
        Animal d = new Dog();
        Animal c = new Cat();

        a.sound();
        d.sound();
        c.sound();
    }
}
```

## 20. Polymorphism — Shape Area

**Problem:** Create an abstract class Shape with an abstract method area(). Implement it in Circle and Square.

```java
abstract class Shape {
    abstract double area();
}

class Circle extends Shape {
    double radius;
    Circle(double radius) { this.radius = radius; }
    double area() { return Math.PI * radius * radius; }
}

class Square extends Shape {
    double side;
    Square(double side) { this.side = side; }
    double area() { return side * side; }
}

public class ShapeDemo {
    public static void main(String[] args) {
        Shape[] shapes = { new Circle(4), new Square(5) };
        for (Shape s : shapes) {
            System.out.println("Area = " + s.area());
        }
    }
}
```

## 21. Interface — Vehicle

**Problem:** Define an interface Vehicle with methods start() and stop(). Implement it in a Car class.

```java
interface Vehicle {
    void start();
    void stop();
}

class Car implements Vehicle {
    public void start() { System.out.println("Car started."); }
    public void stop()  { System.out.println("Car stopped."); }
}

public class InterfaceDemo {
    public static void main(String[] args) {
        Vehicle v = new Car();
        v.start();
        v.stop();
    }
}
```

## 22. Static Members — Counter

**Problem:** Create a class Counter that counts how many objects are created using a static variable.

```java
class Counter {
    static int count = 0;

    Counter() {
        count++;
    }

    static void displayCount() {
System.out.println("Objects created: " + count);
    }
}

public class StaticDemo {
    public static void main(String[] args) {
        new Counter();
        new Counter();
        new Counter();
        Counter.displayCount();
    }
}
```
