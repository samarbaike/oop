
public class Main {
    public static void main(String[] args) {
        // Create student objects
        Student s1 = new Student("Aisha Khan", 19, "S101", 3.75);
        Student s2 = new Student("Raj Patel", 20, "S102", 3.2);

        // Using the methods
        System.out.println("Student 1 Information:");
        System.out.println(s1.getStudentInfo());

        System.out.println("\nStudent 2 Information:");
        System.out.println(s2.getStudentInfo());

        // Demonstrate setter and method
        s1.setAge(21);
        s1.updateGpa(4.0, 3);   // got A in a 3-credit course

        System.out.println("\nAfter updates - Student 1:");
        System.out.println(s1.getStudentInfo());
    }
}