package week3;

public class Employee {
         private int age;
         private double salary;

    public Employee(double salary, int age) {
        this.salary = salary;
        this.age = age;
    }

    public int getAge() {
        return age;
    }

    public void setAge(int age) {
        this.age = age;
    }

    public double getSalary() {
        return salary;
    }

    public void setSalary(double salary) {
        this.salary = salary;
    }

    public static void tellName(){
        System.out.println(" the name of employee is Azat");
    }
}
