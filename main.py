from students import (
     save_students, 
     delete_student,
     display_students,
     register_students,
     search_students,
     update_student)

def menu():
    print("1. Register")
    print("2. View students")
    print("3. Search student")
    print("4. Update student")
    print("5. Delete student")
    print("6. Exit")

def main():
    while True:
        menu()
        try:
            option = int(input("Select an option: "))
            if option == 1:
                register_students()
                save_students()
            elif option == 2:
                display_students()
            elif option == 3:
                search_students()
            elif option == 4:
                if update_student() is True:
                    save_students()
            elif option == 5:
                if delete_student() is True:
                    save_students()
            elif option == 6:
                print("Come again later")
                break
            else:
                print("Enter a valid option")

        except ValueError:
            print("Option must be integer")

if __name__ == "__main__":
    main()