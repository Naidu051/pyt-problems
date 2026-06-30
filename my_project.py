inventory = []
cart = []

while True:

    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1. Owner")
    print("2. User")
    print("3. Exit")

    role = int(input("Enter Choice: "))

    # OWNER SECTION
    if role == 1:

        while True:

            print("\n----- OWNER MENU -----")
            print("1. Add Item")
            print("2. Remove Item")
            print("3. Update Item")
            print("4. View Inventory")
            print("5. View Revenue")
            print("6. Exit")

            choice = int(input("Enter Choice: "))

            # Add Item
            if choice == 1:

                name = input("Enter Item Name: ")
                price = int(input("Enter Price: "))
                quantity = int(input("Enter Quantity: "))

                inventory.append([name, price, quantity])

                print("Item Added Successfully")

            # Remove Item
            elif choice == 2:

                name = input("Enter Item Name To Remove: ")

                found = False

                for item in inventory:

                    if item[0] == name:

                        inventory.remove(item)
                        found = True

                        print("Item Removed Successfully")
                        break

                if found == False:
                    print("Item Not Found")

            # Update Item
            elif choice == 3:

                name = input("Enter Item Name To Update: ")

                found = False

                for item in inventory:

                    if item[0] == name:

                        item[1] = int(input("Enter New Price: "))
                        item[2] = int(input("Enter New Quantity: "))

                        found = True

                        print("Item Updated Successfully")
                        break

                if found == False:
                    print("Item Not Found")

            # View Inventory
            elif choice == 4:

                if len(inventory) == 0:
                    print("Inventory Empty")

                else:

                    print("\nINVENTORY")

                    for item in inventory:

                        print("Name:", item[0],
                              "Price:", item[1],
                              "Quantity:", item[2])

            # View Revenue
            elif choice == 5:
                total = 0

                for item in cart:

                    amount = item[1] * item[2]

                    total = total + amount

                    print("Total Bill =", total)

                    revenue = revenue + total

                    print("Total Revenue =", revenue)

            # Exit Owner
            elif choice == 6:
                break

            else:
                print("Invalid Choice")

    # USER SECTION
    elif role == 2:

        while True:

            print("\n----- USER MENU -----")
            print("1. Add To Cart")
            print("2. Remove From Cart")
            print("3. View Cart")
            print("4. Billing")
            print("5. Exit")

            choice = int(input("Enter Choice: "))

            # Add To Cart
            if choice == 1:

                name = input("Enter Item Name: ")

                found = False

                for item in inventory:

                    if item[0] == name:

                        qty = int(input("Enter Quantity: "))

                        if qty <= item[2]:

                            cart.append([item[0], item[1], qty])

                            item[2] = item[2] - qty

                            print("Added To Cart")

                        else:
                            print("Not Enough Stock")

                        found = True
                        break

                if found == False:
                    print("Item Not Found")

            # Remove From Cart
            elif choice == 2:

                name = input("Enter Item Name To Remove: ")

                found = False

                for item in cart:

                    if item[0] == name:

                        cart.remove(item)

                        found = True

                        print("Removed From Cart")
                        break

                if found == False:
                    print("Item Not Found")

            # View Cart
            elif choice == 3:

                if len(cart) == 0:
                    print("Cart Empty")

                else:

                    total = 0

                    print("\nCART")

                    for item in cart:

                        amount = item[1] * item[2]

                        total = total + amount

                        print(item[0], item[1], item[2], amount)

                    print("Total =", total)

            # Billing
            elif choice == 4:

                if len(cart) == 0:

                    print("Cart Empty")

                else:

                    total = 0

                    print("\n----- BILL -----")

                    for item in cart:

                        amount = item[1] * item[2]

                        total = total + amount

                        print(item[0], "x", item[2], "=", amount)

                    print("Total Bill =", total)

                    revenue = revenue + total

                    cart.clear()

            # Exit User
            elif choice == 5:
                break

            else:
                print("Invalid Choice")

    # Exit Program
    elif role == 3:

        print("Thank You")
        break

    else:
        print("Invalid Choice")
