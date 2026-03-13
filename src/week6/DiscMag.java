package week6;

public class DiscMag extends Magazine{
    @Override
    public void recvNewIssue() {
        super.recvNewIssue();
        System.out.println("add the disk");
    }

    @Override
    public void sellCopy() {
        System.out.println("sell the disk magazine");
    }

    @Override
    public void introduce() {
        System.out.println("this is a disk magazine");
    }

    @Override
    public void sellItem() {
        System.out.println("sell discmagazine");
    }
}
