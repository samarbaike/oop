from character import Warrior, Mage, Griffin, Dragon

def main():
    w = Warrior("Jon Snow", 150, 8)
    m = Mage("Three Eyed Raven", 100, 10)
    g = Griffin("Red Wing", 120, 5)
    d = Dragon("Drogo", 800, 50)

    # =========================================
    # WARRIOR
    # =========================================
    print("=== Warrior Demo ===")
    
    print(f"{w}") 
    w.perform_action() 
    damage = w.attack()
    print(f"Damage dealt: {damage}\n")
    w.level_up()

    # ==========================================
    # MAGE
    # ==========================================
    print("=== Mage Demo ===")
    
    print(f"{m}")
    m.perform_action()
    damage = m.attack()
    print(f"Damage dealt: {damage}")
    m.cast_spell("Fireball")
    mana = m.get_mana()
    print(f"Current mana: {mana}\n")
    m.level_up()

    # ==========================================
    # GRIFFIN
    # ==========================================
    print("=== Griffin Demo ===")
    print(f"{g}")
    g.perform_action()
    damage = g.attack()
    print(f"Damage dealt: {damage}")
    g.fly()
    speed = g.get_flight_speed()
    print(f"Current flight speed: {speed}\n")
    g.level_up()
    # ==========================================
    # DRAGON
    # ==========================================
    print("=== Dragon Demo ===")
    
    print(f"{d}")
    d.perform_action()
    damage = d.attack()
    print(f"Damage dealt: {damage}")
    d.cast_spell("Fireball")
    mana = d.get_mana()
    print(f"Current mana: {mana}")
    d.fly()
    speed = d.get_flight_speed()
    print(f"Current flight speed: {speed}\n")
    d.level_up()

if __name__ == "__main__":
    main()