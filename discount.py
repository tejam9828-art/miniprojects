
def calculate_discount():

    amount = float(input("\nEnter your total bill: "))

    if amount >= 200:
        discount = amount * 0.20

    elif amount >= 100:
        discount = amount * 0.10

    else:
        discount = 0

    final_amount = amount - discount

    print("\n------ BILL DETAILS ------")
    print("Original Bill: Rs.", amount)
    print("Discount: Rs.", discount)
    print("Final Bill: Rs.", final_amount)
    print("--------------------------")
