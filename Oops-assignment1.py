from abc import ABC, abstractmethod
class Employee(ABC):
    def __init__(self,id,name,salary):
        self.__id=id
        self.__name=name
        self.__salary=salary
    def get_id(self):
        return self.__id
    def get_name(self):
        return self.__name
    def get_salary(self):
        return self.__salary
    def display(self):
        print("ID:",self.__id)
   
        print("Name:",self.__name)
    
        print("Salary:",self.__salary)
    def getAnnualSalary(self):
        return self.__salary * 12
    def increaseSalary(self, amount):
        self.__salary += amount
        print("Salary increased. New salary:", self.__salary)
    @abstractmethod
    def calculateBonus(self):
        pass
class payable(ABC):
    @abstractmethod
    def processSalary(self):
        pass
class FulltimeEmployee(Employee,payable):
    def __init__(self,id,name,salary,bonusPercentage):
        super().__init__(id,name,salary)
        self.bonusPercentage=bonusPercentage
    def calculateBonus(self):
        return self.get_salary()*self.bonusPercentage/100
    def processSalary(self):
        print("Processing salary for:",self.get_name())
class PartimeEmployee(Employee,payable):
    def __init__(self,id,name,salary,hoursWorked,hourlyRate):
        super().__init__(id,name,salary)
        self.hoursWorked=hoursWorked
        self.hourlyRate=hourlyRate
    def calculateBonus(self):
        return self.hoursWorked*self.hourlyRate*0.1
    def processSalary(self):
        print("Processing salary for:",self.get_name())
employee1=FulltimeEmployee(1,"XYZ",50000,5)
employee2=PartimeEmployee(2,"MNO",40000,20,300)
employees=[ employee1, employee2 ]
for emp in employees:
    print("Employee Details are:")
    emp.display()
    print("Bonus:",emp.calculateBonus())
    emp.processSalary()
    print("Annual Salary:", emp.getAnnualSalary())
    emp.increaseSalary(500)
        
            
        
            