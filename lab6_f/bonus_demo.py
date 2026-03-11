from employee import Developer, Manager, Designer, Salesperson, HR

def main():
    dev = Developer(9000.0, 3)
    mgr = Manager(11000.0, 12)
    dgr = Designer(7500.0, 16)
    slp = Salesperson(3000.0, 150)
    hr = HR(12000.0)
    emp = [dev, mgr, dgr, slp, hr]
    for employee in emp:
        print(f"{employee.__class__.__name__}: {employee.calculate_bonus()}")

if __name__=="__main__":
    main()