search_name = input("What equipment would you like?")

found = False #assumes equipment has not been found

for item in equipment_list:#loop that checks each equipment object
#if loop checks if the name matches
    if item.get_name().lower() == search_name.lower():#current equipment object is being compared item.show_details() 
        item.show_details() #displays details using polymorphism
        found = True
        
if found == False: #if equipment is not found a message displays that it is unavailable
    print("Equipment unavailable.")

    def borrow_equipment(equipment_list):
    search_ID = int(input("Enter equipment ID code: "))#The string will be converted into a whole number

    found = False

    for item in equipment_list:
        if item.get_ID() == search_ID:#compares the entered ID to the IDs available
        
            found = True
    
            if item.get_availability_status() == "Available":#checks if its status is available
                item.set_availability_status("Borrowed")#item represents the equipment object that was found in the loop.
                #status has now been changes to borrowed
                print("This item has successfully been borrowed")
                #if someone else tries to borrow the same item, the program will show a message stating that it has already been borrowed
            else:
                print("This item has already been borrowed")
    
    if found == False:
        print("Equipment not found.")
    
borrow_equipment(equipment_list)
             