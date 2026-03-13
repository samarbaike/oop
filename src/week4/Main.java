package week4;

public class Main {
    public static void main(String[] args) {
        Book book = new Book("Pushkin");
        System.out.println(book.getAuthor());
        book.setTitle("Onegin");
        book.printTitleOfTheBook();
    }
}
