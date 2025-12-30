import java.util.Scanner;

class Student {
    int roll, marks;
    String name, clas;

    void input() {
        Scanner sc = new Scanner(System.in);
        System.out.print("Roll: ");
        roll = sc.nextInt();
        sc.nextLine();
        System.out.print("Name: ");
        name = sc.nextLine();
        System.out.print("Class: ");
        clas = sc.nextLine();
        System.out.print("Marks: ");
        marks = sc.nextInt();
    }

    void display() {
        System.out.println(roll+" "+name+" "+clas+" "+marks);
    }
}

public class StudentManagementSystem {
    public static void main(String[] args) {
        Student s = new Student();
        s.input();
        s.display();
    }
}
