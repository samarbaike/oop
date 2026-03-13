package week4;

public class Book extends Publication{
    private String author;

    public Book(String author) {
        this.author = author;
    }

    public int orderCopies(int numberOfCopies){
        return numberOfCopies;
    }

    public String getAuthor() {
        return author;
    }

    public void setAuthor(String author) {
        this.author = author;
    }

    public void printAuthorName(){
        System.out.println(author);
    }

    public void printTitleOfTheBook(){
        System.out.println(getTitle());
    }

}
