import random
from entity import Entity
from interfaces import Combatant, Magical, Flyable

class Warrior(Entity, Combatant):
    """
    A combatant that uses brute-force and charges forward
    """
    def __init__(self, name: str, health: int, level:int):
        super().__init__(name, health, level)

    def perform_action(self):
        """Makes warrior charge forward and taunt"""
        print(f"{self._name} is charging")
        self.taunt()

    def attack(self) -> int:
        attack_damage = random.randint(20, 35)
        return attack_damage
    
    def take_damage(self, damage: int):
        self._health -= damage

    def taunt(self):
        print("AAHGHGGAAAAAAAAAAHAGHGHHG")

class Mage(Entity, Combatant, Magical):
    """
    A mage that casts spell and possess additional mana force
    """
    def __init__(self, name: str, health: int, level: int):
        super().__init__(name, health, level)
        self._mana = random.randint(80, 120)

    def perform_action(self):
        """
        ability to cast spells
        """
        print(f"{self._name} is raising his septor")
        self.taunt()
    
    #====Combatant methods====

    def attack(self) -> int:
        attack_damage = random.randint(8, 15)
        return attack_damage
    
    def take_damage(self, damage: int):
        self._health -= damage

    def taunt(self):
        print("Fear me rascals!!!")
    
    #====Magical methods====

    def cast_spell(self, spell_name: str):
        print(f"{self._name} casted - {spell_name}")

    def get_mana(self) -> int:
        return self._mana
    
    def __str__(self):
        basics = super().__str__()
        return f"{basics} [Mana {self._mana}]"

class Griffin(Entity, Combatant, Flyable):
    """
    A Griffin class that inherits abstract methods from abstract class Entity and interfaces Combatant and Flyable
    Possesses medium attack, and has 80-130 km/h speed during the flight
    """
    def __init__(self, name: str, health:int, level: int):
        super().__init__(name, health, level)
        self._speed = random.randint(80, 130)

    def perform_action(self):
        """
        Griffin can extend its wings and fly
        """
        print(f"{self._name} is extending it's wings...")
        self.taunt()

    #==== Combatant methods ====        
    def attack(self) -> int:
        attack_damage = random.randint(10, 25)
        return attack_damage
    
    def take_damage(self, damage: int):
        self._health -= damage

    def taunt(self):
        print("KhkHKHKHhAAAAAAAAAAAHHAHGAHGA")

    # ==== Flyable methods ====
    def fly(self):
        print(f"{self._name} soared to sky in {self._speed}")
    
    def get_flight_speed(self) -> int:
        return self._speed
    
    def __str__(self):
        basics = super().__str__()
        return f"{basics} [Flight speed - {self._speed}]"
    
class Dragon(Entity, Combatant, Magical, Flyable):
    """
    The most strongest character class, inherits from abstract class Entity
    and all interfacse(Combatant, Magical, Flyable).
    """
    def __init__(self, name: str, health : int, level : int):
        super().__init__(name, health, level)
        self._speed = random.randint(150, 200)
        self._mana = random.randint(120, 160)

    def perform_action(self):
        """
        Dragons special attack
        """
        print(f"{self._name} is straightening up, spreading its wings")
        self.taunt()

    # ==== Combatant methods ====
    def attack(self) -> int:
        attack_damage = random.randint(30, 50)
        print(f"{self._name} started blasting fire")
        return attack_damage
    
    def take_damage(self, damage: int):
        self._health -= damage

    def taunt(self):
        print("Ka Ka Ka, dragaon roar-dracon roar")

    # ===== Magical methods ====

    def cast_spell(self, spell_name : str):
        print(f"{self._name} is casting {spell_name}")

    def get_mana(self) -> int:
        return self._mana
    
    # ==== Flyable methods ====
    
    def fly(self):
        print(f"{self._name} flew up the sky")

    def get_flight_speed(self) -> int:
        return self._speed
    
    def __str__(self):
        basics = super().__str__()
        return f"{basics} [Flight speed - {self._speed}, Mana - {self._mana}]"