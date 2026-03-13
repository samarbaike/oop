package week6;


//parent class
public abstract class Publication implements SaleableItem {
    private String title;
    private double price;
    private int copies;

    public Publication() {
            }

    public Publication(String title, double price, int copies) {
        this.title = title;
        this.price = price;
        this.copies = copies;
    }

    public void sellCopy() {
        System.out.println("Sell the publication");
    }

    public void introduce(){
        System.out.println("This is Publication");
    };

    @Override
    public void sellItem() {
        System.out.println("sell publication");
    }


}
