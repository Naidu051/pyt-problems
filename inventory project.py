


inventory = []
cart = []
while True:
    print('*'*10,  "Inventory", '*'*10)
    print("1.Owner")
    print("2.user")
    print("3.Exit")
    choice = int(input ("Enter your choice: "))
    if choice == 1:
        while True:
            print('*'*10, "OWNER MENU", '*'*10)
            print("1. Add Item")
            print("2. Remove Item")
            print("3. Update Item")
            print("4. View Inventory")
            print("5. View Revenue")
            print("6. Exit")
            choice = int(input("Enter a number: "))
            if choice ==1:
                name = input("Enter a item name:")
                price = int(input("Enter a price: "))
                quantity = float(input("Enter a quantity:"))
                inventory.append([name,price,quantity])
                print("Item added Successfully")
            elif choice == 2:
                print('*'*5,  "Remove Item", '*'*10)
                item_name  = input("Enter a item name:")
                for item in inventory:
                    if item[0]==item_name:
                        inventory.remove(item)
                        print("Item removed Sucessfully")
                        break
                else:
                    print("Item not found")
            elif choice == 3:
                
                name = input("Enter item name to update: ")

                for item in inventory:

                    if item[0] == name:

                        item[1] = int(input("Enter new price: "))
                        item[2] = int(input("Enter new quantity: "))

                        print("Item Updated Successfully")

                        break

                else:

                    print("Item Not Found")

            elif choice == 4:
                
                for item in inventory:
                    print("name:",item[0])
                    print("price:",item[1])
                    print("quantity",item[2])
                    print()

            elif choice == 5:
                print("View Revenue")

            elif choice == 6:
                break

            else:
                print("Invalid Choice")
        
    elif choice == 2:
        while True:
            
            print('*'*10, 'User Menu','*'*10)
            print("1. Add Cart")
            print("2. Remove Cart")
            print("3. Modify Cart")
            print("4. View Cart")
            print("5. Billing")
            print("6. Exit")

            choice = int(input("Enter Choice: "))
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
            elif choice ==2:
                print("remove cart")
                
            elif choice ==3:
                print("Modify Cart:")
            
            elif choice ==4:
                if len(cart) == 0:

                    print("Cart Empty")

                else:

                    for item in cart:

                        print("Name:", item[0])
                        print("Price:", item[1])
                        print("Quantity:", item[2])
                        print()
            elif choice == 5:
                print("Billing")
            elif choice ==6:
                print("exit")
                break
            else:
                print("Invalid choice")
    elif choice ==3:
        print("Thankyou")
        break
    else:
        ("Invalid choice")
