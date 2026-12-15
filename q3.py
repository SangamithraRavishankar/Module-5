class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getName(self):
        return self.name

    def getAge(self):
        return self.age


class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department

    def getEmployeeDetails(self):
        print("\n--- Employee Details ---")
        print(f"Name        : {self.getName()}")
        print(f"Age         : {self.getAge()}")
        print(f"Employee ID : {self.employee_id}")
        print(f"Department  : {self.department}")


class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print("\n--- Patient Details ---")
        print(f"Name       : {self.getName()}")
        print(f"Age        : {self.getAge()}")
        print(f"Patient ID : {self.patient_id}")
        print(f"Disease    : {self.disease}")


# Input for Employee
emp_name = input("Enter Employee Name: ")
emp_age = int(input("Enter Employee Age: "))
emp_id = input("Enter Employee ID: ")
emp_dept = input("Enter Department: ")
emp = Employee(emp_name, emp_age, emp_id, emp_dept)

# Input for Patient
pat_name = input("\nEnter Patient Name: ")
pat_age = int(input("Enter Patient Age: "))
pat_id = input("Enter Patient ID: ")
pat_disease = input("Enter Disease: ")
pat = Patient(pat_name, pat_age, pat_id, pat_disease)

# Display details
emp.getEmployeeDetails()
pat.getPatientDetails()
