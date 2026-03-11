from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, base_salary: float = 0.0):
        self._base_salary = base_salary

    @abstractmethod
    def calculate_bonus(self) -> float:
        pass

class Developer(Employee):
    def __init__(self, base_salary : float, projects_completed : int):
        super().__init__(base_salary)
        self._projects_completed = projects_completed

    def calculate_bonus(self) -> float:
        return self._base_salary*0.15 + self._projects_completed*500
    
class Manager(Employee):
    def __init__(self, base_salary : float, team_size : int):
        super().__init__(base_salary)
        self._team_size = team_size
    
    def calculate_bonus(self) -> float:
        return self._base_salary*0.10 + (2000 if self._team_size >= 8 else 800)
    
class Designer(Employee):
    def __init__(self, base_salary:float, design_awards:int):
        super().__init__(base_salary)
        self._design_awards = design_awards

    def calculate_bonus(self) -> float:
        return self._base_salary*0.12 + self._design_awards*300
    
class Salesperson(Employee):
    def __init__(self, base_salary : float, total_sales : int):
        super().__init__(base_salary)
        self._total_sales = total_sales

    def calculate_bonus(self) -> float:
        return self._base_salary*0.20 + self._total_sales*0.05
    
class HR(Employee):
    def __init__(self, base_salary : float):
        super().__init__(base_salary)

    def calculate_bonus(self) -> float:
        return 1500.0