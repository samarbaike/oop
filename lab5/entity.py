from abc import ABC, abstractmethod

class Entity(ABC):
    def __init__(self, name: str, health: int, level: int):
        self._name = name
        self._health = health
        self._level = level

    def level_up(self):
        self._level += 1
        self._health += 10
        print("Entity leveled up")
    
    def is_alive(self) -> bool:
        return self._health>0
        
    @property
    def name(self):
        return self._name
    
    @property
    def health(self):
        return self._health
    
    @property
    def level(self):
        return self._level
    
    @abstractmethod
    def perform_action(self):
        pass

    def __str__(self):
        return f"{self._name} (Lv {self._level}, HP {self._health})"

