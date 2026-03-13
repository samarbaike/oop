package week5;

public class BookShop {
    public static void main(String[] args) {
        Book b = new Book("Onegin");
        Magazine m = new Magazine();

        b.sellCopy();
        m.sellCopy();
    }
}
