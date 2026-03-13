package week6;

public class Book extends Publication {
    private String author;

    public Book() {
    }

    public Book(String title, double price, int copies, String author){
        super(title, price, copies);
        this.author = author;
    }

    @Override
    public void sellCopy() {
        System.out.println("sell the book");
    }

    @Override
    public void introduce() {
        System.out.println("This is a book class object");
    }

    @Override
    public void sellItem() {
        System.out.println("sell Book");
    }
}
