# Rent Calculator
# Rent of the room
# Food charge
# Electricity charge 
# Unit charge
# Persons lving in room 

rent_of_room= int(input("Enter the rent of the room: "))
food_charge= int(input("Enter the food charge: "))
electricity_charge= int(input("Enter the electricity charge: "))
unit_charge= int(input("Enter the unit charge: "))
persons_living_in_room= int(input("Enter the number of persons living in the room: "))
total_charge= electricity_charge * unit_charge
total_rent= (rent_of_room + food_charge + total_charge)/persons_living_in_room
print(f"total amount every person has to pay is : {total_rent} ")