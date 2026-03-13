from employee import Employee, BonusCalculator

def main():
    print("Bonus Calculator with If Else")
    print(f"Developer: {BonusCalculator.calculate_bonus_if_else(Employee(role="Developer", 
                                                                         base_salary=9000.0,
                                                                         projects_completed=3))}")
    print(f"Manager: {BonusCalculator.calculate_bonus_if_else(Employee(role="Manager", 
                                                                         base_salary=11000.0,
                                                                         team_size=12))}")
    print(f"Designer: {BonusCalculator.calculate_bonus_if_else(Employee(role="Designer", 
                                                                         base_salary=7500.0,
                                                                         design_awards=16))}")
    print(f"Salesperson: {BonusCalculator.calculate_bonus_if_else(Employee(role="Salesperson", 
                                                                         base_salary=3000.0,
                                                                         total_sales=150))}")
    print(f"HR Specialist: {BonusCalculator.calculate_bonus_if_else(Employee(role="HR", 
                                                                         base_salary=12000.0))}")
    print(f"\nBonus calculator with Match-Case")
    print(f"Developer: {BonusCalculator.calculate_bonus_match(Employee(role="Developer", 
                                                                         base_salary=9000.0,
                                                                         projects_completed=3))}")
    print(f"Manager: {BonusCalculator.calculate_bonus_match(Employee(role="Manager", 
                                                                         base_salary=11000.0,
                                                                         team_size=12))}")
    print(f"Designer: {BonusCalculator.calculate_bonus_match(Employee(role="Designer", 
                                                                         base_salary=7500.0,
                                                                         design_awards=16))}")
    print(f"Salesperson: {BonusCalculator.calculate_bonus_match(Employee(role="Salesperson", 
                                                                         base_salary=3000.0,
                                                                         total_sales=150))}")
    print(f"HR Specialist: {BonusCalculator.calculate_bonus_match(Employee(role="HR", 
                                                                         base_salary=12000.0))}")

if __name__=="__main__":
    main()