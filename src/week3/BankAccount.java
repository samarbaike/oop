package week3;

public class BankAccount {
    private double balance;
    //alt + insert

    public BankAccount() {
    }
    public BankAccount(double balance) {
        this.balance = balance;
    }

    public double getBalance() {
        return balance;
    }

    public void setBalance(double balance) {
        this.balance = balance;
    }

    public void depositMoney(double amount){
        balance = balance + amount;
        System.out.println("your balance was increased by " + amount);
    }
    public double withdrawMoney(double amount){
        balance = balance - amount;
        return amount;
    }
    public void displayBalance(){
        System.out.println("the balance is " + balance);
    }
}
