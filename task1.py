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