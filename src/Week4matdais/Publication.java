package Week4matdais;


//parent class
public class Publication {
    private String title;
    private double price;
    private int copies;

    public Publication() {
        System.out.println("This is constructor of Parent class");
    }

    public Publication(String title, double price, int copies) {
        this.title = title;
        this.price = price;
        this.copies = copies;
    }
}
