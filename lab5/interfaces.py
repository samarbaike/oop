from abc import ABC, abstractmethod

class Combatant(ABC):

    @abstractmethod
    def attack(self) -> int:
        pass
    
    @abstractmethod
    def take_damage(self, damage: int):
        pass

    @abstractmethod
    def taunt(self):
        pass


class Magical(ABC):

    @abstractmethod
    def cast_spell(self, spell_name: str):
        pass

    @abstractmethod
    def get_mana(self) -> int:
        pass


class Flyable(ABC):

    @abstractmethod
    def fly(self):
        pass

    @abstractmethod
    def get_flight_speed(self) -> int:
        pass 