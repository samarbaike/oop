package week5.interfaces;

public class PhantomAssassin extends Hero implements Stunnable, Silenceable, Movable{
    private boolean stunned = false;
    private boolean silenced = false;
    private float stunEndTime = 0;

    public PhantomAssassin(String name) {
        super(name);
        this.moveSpeed = 305f;
    }

    @Override
    public void moveTo(float x, float y) {
        if(!isStunned()){
            this.x=x;
        }
    }

    @Override
    public float getMovementSpeed() {
        return 0;
    }

    @Override
    public void silence(float duration) {

    }

    @Override
    public boolean isSilenced() {
        return false;
    }

    @Override
    public void stun(float duration) {

    }

    @Override
    public boolean isStunned() {
        return false;
    }
}
