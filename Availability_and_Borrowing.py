search_name = input("What equipment would you like?")

found = False #assumes equipment has not been found

for item in equipment_list:#loop that checks each equipment object
#if loop checks if the name matches
    if item.get_name().lower() == search_name.lower():#current equipment object is being compared item.show_details() 
        item.show_details() #displays details using polymorphism
        found = True
        
if found == False: #if equipment is not found a message displays that it is unavailable
    print("Equipment unavailable.")
             