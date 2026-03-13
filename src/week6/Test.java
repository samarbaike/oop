package week6;

import java.util.ArrayList;
import java.util.List;

public class Test {
    public static void main(String[] args) {
        Magazine m1 = new Magazine();
        Magazine m2 = new Magazine();
        Book b1 = new Book();
        Book b2 = new Book();
        DiscMag dm1 = new DiscMag();
        List<Publication> publications = new ArrayList<>();
        publications.add(b1);
        publications.add(b2);
        publications.add(m1);
        publications.add(m2);
        publications.add(dm1);

        for(Publication publication: publications){
            if(publication instanceof Magazine){
                publication.introduce();
            }
        }
    }
}
