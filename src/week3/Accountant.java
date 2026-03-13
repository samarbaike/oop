package week3;

import javax.print.attribute.standard.DateTimeAtCompleted;
import java.sql.Date;
import java.text.DateFormat;
import java.time.LocalDate;

public class Accountant {

    public double calculateTax(Employee employee){
        return 0.2*employee.getSalary();
    }
    public void tellNameOfEmployee(){
        Employee.tellName();
    }
}
