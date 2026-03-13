package week7;

public class OuterClass {

    public void methodForInnerClass(){
        class MethodInnerClass{

            public MethodInnerClass() {
                System.out.println("MethodInnerClass has been created");
            }

            void add(int a, int b){
                System.out.println(a+b);
            }
        }

        int localA = 10;
        String localName = "Alatoo";

        MethodInnerClass mic = new MethodInnerClass();
        mic.add(3,5);
    }
}
