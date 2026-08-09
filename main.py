print("Welcome to the Holiday Activity Planner")

choice = int(input("Type 1 for Beach Holiday or 2 for Mountain Holiday"))

if choice == 1:
    beach_choice = int(input("Type 1 if you want to go swimming or type 2 if you want build a sand castle"))
    if beach_choice == 1:
        print("You are going to go swimming at the beach")
    elif beach_choice == 2:
        print("You are going to build a sand castle at the beach")
    else:
        print("Invalid input. Please re-run the program")
elif choice == 2:
    Mount_choice = int(input("Type 1 if you want to go Hiking or type 2 if you want to go camping"))
    if Mount_choice == 1:
        print("You are going Hiking in the Mountain")
    elif Mount_choice == 2:
        print("You are going camping in the mountain")
    else:
        print("Invalid Inputt. Please re-run the program")
else:
    print("Invalid Input. Please re-run the program")