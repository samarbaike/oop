package week6;

public class Magazine extends Publication {
    private int orderQty;
    private String currIssue;

    public void adjQty(){
        System.out.println("adjusting Quantity");
    }

    public void recvNewIssue(){
        System.out.println("receiving new issue");
    }

    @Override
    public void sellCopy() {
        System.out.println("sell magazine");
    }

    @Override
    public void introduce() {
        System.out.println("This is a magazine object");
    }


    @Override
    public void sellItem() {
        System.out.println("sell magazine");
    }
}
