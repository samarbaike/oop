package week4;

public class Animal {
    public void makeSound(){
        System.out.println("Animal makes a generic sound");
    }

    static void statMethod(){
        System.out.println("static method");
    }

    static void statMethod2(){
        System.out.println("static method");
    }
}

class Dog extends Animal{
     public void makeSound(){
         super.makeSound();
         System.out.println("Dog barks");
     }
}
