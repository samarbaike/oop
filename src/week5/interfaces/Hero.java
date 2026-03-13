package week5.interfaces;

public class Hero {
    protected String name;
    protected float hp = 1000f;
    protected float mana = 500f;
    protected float x, y;
    protected float moveSpeed = 300f;

    public Hero(String name){
        this.name = name;
    }

    public String getName() {
        return name;
    }

    public void takeDamage(float amount){
        hp -= amount;
        if(hp<0) hp=0;
    }
}
