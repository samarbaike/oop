package week6;

public class MethodOverloading {

    public int add(int a, int b){
        return a+b;
    }

    public double add(double a, double b){
        return a+b;
    }

    public double add(int a, double b){
        return a+b;
    }

    public double add(double a, int b){
        return a+b;
    }

    public String add(String a, String b){
        return a+b;
    }

}
