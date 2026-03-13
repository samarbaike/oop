public class Student {
    private String name;
    private int age;
    private String studentId;
    private double gpa;
    private boolean isActive;

    public Student(){
        this.name="Unknown";
        this.age=0;
        this.studentId="Not assigned";
        this.gpa=0.0;
        this.isActive=false;
    }

    public Student(String name, int age, String studentId, double gpa){
        this.name = name;
        this.age = age;
        this.studentId = studentId;
        this.gpa = gpa;
        this.isActive = true;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public int getAge() {
        return age;
    }

    public void setAge(int age) {
        if(age>=15 && age<=100){
        this.age = age;}
    }

    public String getStudentId() {
        return studentId;
    }

    public void setStudentId(String studentId) {
        this.studentId = studentId;
    }

    public double getGpa() {
        return gpa;
    }

    public void setGpa(double gpa) {
        if(gpa>=0.0 && gpa<=4.0);
        this.gpa = gpa;
    }

    public boolean isActive() {
        return isActive;
    }

    public void setActive(boolean active) {
        isActive = active;
    }

    public void updateGpa(double newGradePoints, int credits) {
        // Simplified GPA update example
        double currentTotalPoints = this.gpa * 15; // assuming 15 credits so far
        double newTotalPoints = currentTotalPoints + (newGradePoints * credits);
        int newTotalCredits = 15 + credits;

        this.gpa = newTotalPoints / newTotalCredits;
    }

    public String getStudentInfo() {
        return "Name       : " + name + "\n" +
                "Student ID : " + studentId + "\n" +
                "Age        : " + age + "\n" +
                "GPA        : " + String.format("%.2f", gpa) + "\n" +
                "Status     : " + (isActive ? "Active" : "Inactive");
    }


}