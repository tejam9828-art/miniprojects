def canteen_menu():
    print("\n===== CANTEEN DISCOUNT CHECKER =====")
    print("1. Calculate Discount")
    print("2. Validate Coupon")
    print("3. Exit")

while True:
    canteen_menu()

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            bill = float(input("Enter bill amount: "))

            if bill >= 500:
                discount = bill * 0.10
            else:
                discount = bill * 0.05

            print("Original Bill:", bill)
            print("Discount:", discount)
            print("Final Bill:", bill - discount)

        elif choice == 2:
            coupon = input("Enter coupon code: ")

            if coupon == "SAVE10":
                print("Valid Coupon! 10% Discount")
            else:
                print("Invalid Coupon!")

        elif choice == 3:
            print("Thank you! Visit Again.")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")