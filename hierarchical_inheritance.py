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
        print(f"Employee Name: {self.getName()}, Age: {self.getAge()}, ID: {self.employee_id}, Department: {self.department}")

class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print(f"Patient Name: {self.getName()}, Age: {self.getAge()}, ID: {self.patient_id}, Disease: {self.disease}")

emp_name = input("Enter employee name: ")
emp_age = int(input("Enter employee age: "))
emp_id = input("Enter employee ID: ")
emp_dept = input("Enter employee department: ")
emp = Employee(emp_name, emp_age, emp_id, emp_dept)

pat_name = input("Enter patient name: ")
pat_age = int(input("Enter patient age: "))
pat_id = input("Enter patient ID: ")
pat_disease = input("Enter patient disease: ")
pat = Patient(pat_name, pat_age, pat_id, pat_disease)

print("\n--- Employee Details ---")
emp.getEmployeeDetails()
print("--- Patient Details ---")
pat.getPatientDetails()
