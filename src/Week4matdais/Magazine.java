package Week4matdais;

public class Magazine extends Publication{
    private int orderQty;
    private String currIssue;

    public void adjQty(){
        System.out.println("adjusting Quantity");
    }

    public void recvNewIssue(){
        System.out.println("receiving new issue");
    }
}
