#This file displays classes and the menu

class Equipment:#parent class
    def __init__(self, name, ID, availability_status):#__init___ automatically runs when an object is created. It sets up the objects starting informtion  
        self.__name = name #encapsulation - data in this class is no longer prone to changes made from other code 
        self.__ID = ID #stores the objects ID inside the object
        self.__availability_status = availability_status
        
    def get_name(self):#self_name access the name attribute stored on that specific object
        return self.__name #sends method back wherever it is called
        
    def get_ID(self):
        return self.__ID
        
    def set_ID(self, value):#Checks if new values make sense before saving it
        if value < 0:
            return False
        self.__ID = value #checks if self.__ID is similar to value
        return True
        
    def get_availability_status(self):
        return self.__availability_status
        
    def set_availability_status(self, status):
        self.__availability_status = status 

    def show_details(self):#polymorphism- same method name can behave differently depending on which object is using it
        print("Name: ", self.get_name()," ", "ID: ", self.get_ID(), " ", "Stauts: ", " ", self.get_availability_status())
        
class Computer(Equipment):
    def __init__(self, name, ID, availability_status, brand):#a new attribute has been introduced
        super().__init__(name, ID, availability_status)#uses parent class's method 
        self.__brand = brand
        
    def get_brand(self):
        return self.__brand
        
    def set_brand(self, value):
        if value <= 0:#rejects value less than or equal to 0
            return False
        self.__storage = value
        return True
        
    def show_details(self):#must match the method in parent class
        print("Name: ",self.get_name(), " ", "ID: ", self.get_ID(), " ", "Status: ", " ", self.get_availability_status(), " ", "Brand: ",(self.get_brand()))#overriding the parent's method due to the method get_storage() 
    

class Electronic(Equipment):
    def __init__(self, name, ID, availability_status, volts):
        super().__init__(name, ID, availability_status)
        self.__volts = volts 
        
    def get_volts(self):
        return self.__volts
        
    def set_volts(self, value):
        if value == "":#rejects empty strings
            return False
        self.__volts = value
        return True
        
    def show_details(self):
        print("Name: ", self.get_name()," ", "ID: ", self.get_ID(), " ", "Status: ", " ", self.get_availability_status(), " ", "Volts: ", str(self.get_volts()) + " V")#specified the measurement unit 'V'

equipment_list = []#empty list. User will type the item they want and either of the objects will come and plant themselves within the list
loan_list = [] #store each loan record

laptop101 = Computer("Laptop", 3010, "Available", "HP")#creates a Computer object
equipment_list.append(laptop101)#.append() adds this list of the objects (e.g: laptop101) to the empty list

laptop102 = Computer("Laptop", 2015, "Available", "Lenovo")
equipment_list.append(laptop102)

laptop103 = Computer("Laptop", 4050, "Available", "Dell")
equipment_list.append(laptop103)

arduino_kit101 = Electronic("Arduino kit", 3500, "Available", 5)#creates an electronic object
equipment_list.append(arduino_kit101)#adds the object into the empty list

arduino_kit102 = Electronic("Arduino kit", 1010, "Available", 3.3)
equipment_list.append(arduino_kit102)

arduino_kit103 = Electronic("Arduino kit", 1000, "Available", 1.8)
equipment_list.append(arduino_kit103)

 class Loan:
    def __init__(self, borrower_name, equipment_ID):
        self.__borrower_name = borrower_name
        self.__equipment_ID = equipment_ID
        
    def get_borrower_name(self):
        return self.__borrower_name
        
    def get_equipment_ID(self):
        return self.__equipment_ID
        
    def show_loan_details(self):
        print(self.get_borrower_name(), self.get_equipment_ID())
        
borrower_name = (input("Enter name: "))
equipment_ID = item.get_ID()
loan01 = Loan(borrower_name, equipment_ID)
loan_list.append(loan01)            