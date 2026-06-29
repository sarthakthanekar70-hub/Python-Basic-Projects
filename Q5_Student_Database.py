def student_database():
    students = {}

    while True:
        print("\n1.Add")
        print("2.Search")
        print("3.Display")
        print("4.Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            roll = input("Roll: ")
            name = input("Name: ")
            age = input("Age: ")
            city = input("City: ")

            students.update({
                roll: {
                    "Name": name,
                    "Age": age,
                    "City": city
                }
            })

        elif choice == "2":
            roll = input("Enter Roll: ")
            print(students.get(roll, "Not Found"))

        elif choice == "3":
            for roll, data in students.items():
                print(roll, data)

        elif choice == "4":
            break

        else:
            print("Invalid Choice")

student_database()
