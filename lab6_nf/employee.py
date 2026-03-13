class Employee:
    def __init__(self, role: str, base_salary: float, projects_completed: int = 0, team_size: int = 0,
                 design_awards: int = 0, total_sales: float = 0.0):
        self._role = role
        self._base_salary = base_salary
        self._projects_completed = projects_completed
        self._team_size = team_size
        self._design_awards = design_awards
        self._total_sales = total_sales

    #getters
    @property
    def role(self) -> str:
        return self._role
    
    @property
    def base_salary(self) -> float:
        return self._base_salary
    
    @property
    def projects_completed(self) -> int:
        return self._projects_completed
    
    @property
    def team_size(self) -> int:
        return self._team_size
    
    @property
    def design_awards(self) -> int:
        return self._design_awards
    
    @property
    def total_sales(self) -> float:
        return self._total_sales
    

class BonusCalculator:
    @staticmethod
    def calculate_bonus_if_else(emp:Employee) -> float:
        if emp.role == "Developer":
            return emp.base_salary * 0.15 + emp.projects_completed*500
        elif emp.role == "Manager":
            if emp.team_size >= 8:
                return emp.base_salary*0.10 + 2000
            else:
                return emp.base_salary*0.10 + 800
        elif emp.role == "Designer":
            return emp.base_salary*0.12 + emp.design_awards * 300
        elif emp.role == "Salesperson":
            return emp.base_salary*0.20 + emp.total_sales*0.05
        elif emp.role == "HR":
            return 1500.0
        else:
            raise ValueError(f"Unknown employee role: {emp.role}")
    
    @staticmethod
    def calculate_bonus_match(emp : Employee) -> float:
        match emp.role:
            case "Developer":
                return emp.base_salary * 0.15 + emp.projects_completed*500
            case "Manager":
                return emp.base_salary*0.10 + (2000 if emp.team_size >= 8 else 800)
            case "Designer":
                return emp.base_salary*0.12 + emp.design_awards*300
            case "Salesperson":
                return emp.base_salary*0.20 + emp.total_sales*0.05
            case "HR":
                return 1500.0                
            case _:
                raise ValueError(f"Unknown Error: {emp.role}")