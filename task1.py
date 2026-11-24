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

#creates the equipment objects and shows all of them
equipment_list = []
laptop101 = Computer("Laptop", 3010, "Available", 512)#creates a Computer object
equipment_list.append(laptop101)#adds list the object to the list

tablet102 = Computer("Tablet", 2015, "Available", 256)
equipment_list.append(tablet102)

hard_drive103 = Computer("Hard drive", 4050, "Available", 500)
equipment_list.append(hard_drive103)

arduino_kit101 = Electronic("Arduino kit", 3500, "Available", 5)#creates an electronic object
equipment_list.append(arduino_kit101)#adds the object into the empty list

microconttrollers102 = Electronic("Microcontroller", 1010, "Available", 3.3)
equipment_list.append(microconttrollers102)

multimeters103 = Electronic("Multimeters", 1000, "Available", 600)
equipment_list.append(multimeters103)

search_name = input("What equipment would you like?")

found = False #assumes equipment has not been found

for item in equipment_list:#loop that checks each equipment object
#if loop checks if the name matches
    if item.get_name().lower() == search_name.lower():#current equipment object is being compared item.show_details() 
        item.show_details() #displays details using polymorphism
        found = True
        
if found == False: #if equipment is not found a message displays that it is unavailable
    print("Equipment unavailable.")
             