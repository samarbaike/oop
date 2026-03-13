package week5;

public class Book extends Publication {
    private String author;

    public Book(String author) {
        this.author = author;
    }

    public int orderCopies(int numberOfCopies){
        return numberOfCopies;
    }

    @Override
    public void sellCopy() {
        System.out.println("Book has been sold");
    }
}
