package Week4matdais;

public class Book extends Publication {
    private String author;

    public Book() {
    }

    public Book(String title, double price, int copies, String author){
        super(title, price, copies);
        this.author = author;
    }


}
