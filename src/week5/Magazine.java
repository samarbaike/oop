package week5;

public class Magazine extends Publication {
    private int orderQty;
    private String currIssue;

    public void adjustQty(){
        System.out.println("adjusting");
    }

    public String recvNewIssue(String currentIssue){
        return "currentIssue";
    }

    @Override
    public void sellCopy() {
        System.out.println("Magazine has been sold");
    }
}
