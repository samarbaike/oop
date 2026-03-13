package week5.interfaces;

public interface Stunnable {
    void stun(float duration);
    boolean isStunned();
}

interface Silenceable {
    void silence(float duration);
    boolean isSilenced();
}

interface Movable {
    void moveTo(float x, float y);
    float getMovementSpeed();
}

interface SpellCaster{
    void castSpell(int spellId, float x, float y);
    boolean canCast();
}