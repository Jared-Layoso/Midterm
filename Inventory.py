while True:
    print("\nInventory Menu")
    print("1. Add Item")
    print("2. View Items")
    print("3. Update Item Quantity")
    print("4. Delete Item")
    print("5. Exit Menu")

    choice = input("Enter (1-5): ")

    if choice == "1":
        name = input("Enter Item name: ")
        quant = input("Enter Item quantity: ")
        with open("List.txt", "a") as file:
            file.write(f"{name}, {quant}\n")
        print("Item record added successfully.")
    
    elif choice == "2":
        try:
            with open("List.txt", "r") as file:
                records = file.readlines()
                if records:
                    print("\nItem Records: ")
                    for record in records:
                        print(record.strip())
                else:
                    print("No Records found.")
        except FileNotFoundError:
            print("No Records found.")
    
    elif choice == "3":
        name = input("Enter Item name to update Quantity: ")
        try:
            with open("List.txt", "r") as file:
                records = file.readlines()
            updated_records = []
            found = False
            for record in records:
                if record.startswith(name + ","):
                    quant = input("Enter new quantity: ")
                    updated_records.append(f"{name}, {quant}\n")
                    found = True
                else:
                    updated_records.append(record)
            if found:
                with open("List.txt", "w") as file:
                    file.writelines(updated_records)
                print("Item record updated successfully.")
            else:
                print("Item record not found")
        except FileNotFoundError:
            print("No Item record found.")
    
    elif choice == "4":
        name = input("Enter Item Name to delete:")
        try:
            with open("List.txt", "r")as file:
                record = file.readlines()
            updated_records = [
                record for record in record if not record.startswith(name + ",")
            ]
            if len(updated_records) < len(record):
                with open("List.txt", "w") as file:
                    file.writelines(updated_records)
                print("Item record deleted.")
            else:
                print("Item record not found.")
        except FileNotFoundError:
            print("No Item record found.")
    
    elif choice == "5":
        print("Exiting Menu...")
        break
    else:
        print("Invalid Choice!")
