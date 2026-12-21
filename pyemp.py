
class Employee:
    def __init__(self, employee_id, name, basic_salary, bonus, tax):
        self.employee_id = employee_id
        self.name = name
        self.basic_salary = basic_salary
        self.bonus = bonus
        self.tax = tax

    # Calculate net salary
    def calculate_salary(self):
        return self.basic_salary + self.bonus - self.tax

    # Display employee details
    def display_details(self):
        print("\n------ EMPLOYEE DETAILS ------")
        print("Employee ID :", self.employee_id)
        print("Name        :", self.name)
        print("Basic Salary: Rs.", self.basic_salary)
        print("Bonus       : Rs.", self.bonus)
        print("Tax         : Rs.", self.tax)
        print("Net Salary  : Rs.", self.calculate_salary())


class PayrollManagement:
    def __init__(self):
        self.employees = []

    # Get valid text input
    def get_text(self, message):
        while True:
            value = input(message).strip()

            if value:
                return value

            print("Input cannot be empty!")

    # Get valid number input
    def get_number(self, message):
        while True:
            value = input(message).strip()

            try:
                if not value:
                    print("Input cannot be empty!")
                    continue

                number = float(value)

                if number < 0:
                    print("Number cannot be negative!")
                    continue

                return number

            except ValueError:
                print("Please enter a valid number!")

    # Add employee
    def add_employee(self):
        print("\n------ ADD EMPLOYEE ------")

        employee_id = self.get_text("Enter Employee ID: ")

        for emp in self.employees:
            if emp.employee_id == employee_id:
                print("Employee ID already exists!")
                return

        name = self.get_text("Enter Name: ")
        basic_salary = self.get_number("Enter Basic Salary: ")
        bonus = self.get_number("Enter Bonus: ")
        tax = self.get_number("Enter Tax: ")

        if tax > basic_salary + bonus:
            print("Tax cannot be greater than total salary!")
            return

        emp = Employee(
            employee_id, name, basic_salary, bonus, tax
        )

        self.employees.append(emp)

        print("Employee added successfully!")

    # View all employees
    def view_employees(self):
        print("\n------ ALL EMPLOYEES ------")

        if not self.employees:
            print("No employee records found!")
            return

        for emp in self.employees:
            emp.display_details()

    # Search employee
    def search_employee(self):
        employee_id = self.get_text("Enter Employee ID: ")

        for emp in self.employees:
            if emp.employee_id == employee_id:
                emp.display_details()
                return

        print("Employee not found!")

    # Generate payroll
    def generate_payroll(self):
        employee_id = self.get_text("Enter Employee ID: ")

        for emp in self.employees:
            if emp.employee_id == employee_id:
                print("\n------ PAYROLL DETAILS ------")
                print("Employee ID :", emp.employee_id)
                print("Employee Name:", emp.name)
                print("Basic Salary: Rs.", emp.basic_salary)
                print("Bonus       : Rs.", emp.bonus)
                print("Tax         : Rs.", emp.tax)
                print("Net Salary  : Rs.", emp.calculate_salary())
                print("Payroll generated successfully!")
                return

        print("Employee not found!")

    # Main menu
    def menu(self):
        while True:
            print("\n==============================")
            print(" EMPLOYEE PAYROLL MANAGEMENT")
            print("==============================")
            print("1. Add Employee")
            print("2. View All Employees")
            print("3. Search Employee")
            print("4. Generate Payroll")
            print("5. Exit")
            print("==============================")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_employee()

            elif choice == "2":
                self.view_employees()

            elif choice == "3":
                self.search_employee()

            elif choice == "4":
                self.generate_payroll()

            elif choice == "5":
                print("Thank you for using Payroll Management System!")
                break

            else:
                print("Invalid choice! Enter a number from 1 to 5.")


# Main program
if __name__ == "__main__":
    try:
        payroll = PayrollManagement()
        payroll.menu()

    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed safely.")
