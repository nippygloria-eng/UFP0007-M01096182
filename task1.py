class Equipment:
    def __init__(self, name, ID, availability_status):
        self.__name = name
        self.__ID = ID
        self.__availability_status = availability_status
        
    def get_name(self):#self_name access the name attribute stored on that specific object
        return self.__name #sends method back wherever it is called
        
    def get_ID(self):
        return self.__ID
        
    def set_ID(self, value):#Checks if new values make sense before saving it
        if value < 0:
            return False
        self.__ID = value
        return True
        
    def get_availability_status(self):
        return self.__availability_status
        
    def set_availability_status(self, status):
        self.__availability_status = status 

 def show_details(self):#polymorphism- same method name can behave differently depending on which object is using it
        print(self.get_name(), self.get_ID(), self.get_availability_status())
        
class Computer(Equipment):
    def __init__(self, name, ID, availability_status, storage):#a new attribute has been introduced
        super().__init__(name, ID, availability_status)#uses parent class's method 
        self.__storage = storage
        
    def get_storage(self):
        return self.__storage
        
    def set_storage(self, value):
        if value <= 0:#rejects value less than or equal to 0
            return False
        self.__storage = value
        return True
        
    def show_details(self):#must match the method in parent class
        print(self.get_name(), self.get_ID(), self.get_availability_status(), self.get_storage())#overriding the parent's method due to the get_storage() 

        class Electronic(Equipment):
    def __init__(self, name, ID, availability_status, volts):
        super().__init__(name, ID, availability_status)
        self.__volts = volts 
        
    def get_voltage(self):
        return self.__volts
        
    def set_voltage(self, value):
        if value <= 0:
            return False
        self.__volts = value
        return True
        
    def show_details(self):
        print(self.get_name(), self.get_ID(), self.get_availability_status(), self.get_volts())
             