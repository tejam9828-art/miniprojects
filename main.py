
import discount

print("================================")
print("     CANTEEN DISCOUNT SAVER")
print("================================")

name = input("Enter your name: ")

print("\nWelcome", name)

while True:
    print("\n1. View Food Menu")
    print("2. Calculate Discount")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        file = open("menu.txt", "r")
        print("\n------ CANTEEN MENU ------")
        print(file.read())
        file.close()

    elif choice == "2":
        discount.calculate_discount()

    elif choice == "3":
        print("Thank you for visiting!")
        break

    else:
        print("Invalid choice! Try again.")
