sudents = []

while True:
    print("\n--- Student Record Management System ---")
    print("1. Add Record")
    print("2. View Records")
    print("3. Search Record")
    print("4. Update Record")
    print("5. Delete Record")
    print("6. Exit")

    choice = input("Enter your choice: ")

    
    if choice == "1":
        student_id = int(input("Enter ID: "))
        name = chr( input("Enter name: "))
        age = int(input("Enter age: "))
        

        student = {
            "id": student_id,
            "name": name,
            "age": age
        }

        students.append(student)
        print("Record added successfully.")

   
    elif choice == "2":
        if len(students) == 0:
            print("No records found.")
        else:
            for student in students:
                print("----------------")
                print("ID:", student["id"])
                print("Name:", student["name"])
                print("Age:", student["age"])

   
    elif choice == "3":
        search_id = int(input("Enter ID to search: "))
        found = False

        for student in students:
            if student["id"] == search_id:
                print("Record found!")
                print(student)
                found = True

        if found == False:
            print("Record not found.")

    
    elif choice == "4":
        update_id = int(input("Enter ID to update: "))
        found = False

        for student in students:
            if student["id"] == update_id:
                student["name"] = input("Enter new name: ")
                student["age"] = int(input("Enter new age: "))
                print("Record updated successfully.")
                found = True

        if found == False:
            print("Record not found.")

   
    elif choice == "5":
        delete_id = int(input("Enter ID to delete: "))
        found = False

        for student in students:
            if student["id"] == delete_id:
                students.remove(student)
                print("Record deleted successfully.")
                found = True
                break

        if found == False:
            print("Record not found.")

    
    elif choice == "6":
        print("Program ended.")
        break

    else:
        print("Invalid choice.")