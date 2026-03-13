package week7;

public class InitializerExample extends ParentInitializerClass{

    public InitializerExample() {
        System.out.println("This is a constructor");
    }
    //initializer block is excuted before constructor
    static {
        System.out.println("This is initializer block");
    }
    @Override
    public void display() {
        System.out.println("This is a child class");
    }
}
