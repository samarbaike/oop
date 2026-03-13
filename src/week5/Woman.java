package week5;

public class Woman extends Human implements Driver{

    @Override
    public void goToCourse() {
        System.out.println("went to course");
    }

    @Override
    public void passTheory() {
        System.out.println("pass theoretical exam");
    }

    @Override
    public void passPracticalTest() {
        System.out.println("pass practical exam");
    }
}
