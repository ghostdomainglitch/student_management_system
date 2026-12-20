
import json
def load_student():
    try:
        with open("students.json", "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []
    except FileNotFoundError:
        return []

students = load_student()

def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

def display_students():
    if len(students) < 1:
        print("There are no registered students")
    else:
        for user in students:
            print(f"Name: {user['name']}")
            print(f"Age: {user['age']}")
            print(f"Course: {user['course']}")

def register_students():
    while True:
        name = input("Input name: ")
        while True:
            try:
                age = int(input("Input age: "))
                if age <= 0:
                    print("Age cannot be 0 or less")
                    continue
                break
            except ValueError:
                print("enter a valid age")
                continue
        course = input("Input course: ")
        student = {
            'name' : name,
            'age' : age,
            'course' : course
        }
        students.append(student)

        while True:
                re_register = input("Do you want to re-register?(yes or no) ").lower()
                if re_register == 'yes':
                    break
                elif re_register == "no":
                    print("Thanks for registering")
                    break
                else:
                    print("Enter a valid input")
        if re_register == "no":
            break
def menu():
    print("1. Register")
    print("2. View students")
    print("3. Search student")
    print("4. Update student")
    print("5. Delete student")
    print("6. Exit")

def search_students():
    search_name = input("Enter name: ").strip().lower()
    for user in students:
        if user['name'].lower() == search_name:
            print(f"Name: {user['name']}")
            print(f"Age: {user['age']}")
            print(f"Course: {user['course']}")
            break
    else:
        print("Student not found")
def update_student():
    search_name = input("Enter name: ").strip().lower()
    for user in students:
        if user['name'].lower() == search_name:
            new_course = input("Enter a new course: ")
            user['course'] = new_course
            print("student course updated successfully")
            while True:
                try:
                    new_age = int(input("Enter a new age: "))
                    if new_age <= 0:
                        print("Age cant be less than 1")
                        continue
                    else:
                        user['age'] = new_age
                        print("student age updated successfully")
                    break
                except ValueError:
                    print("Enter a valid age")
            
            return True
        
    else:
        print("Student not found")
        return False
    
def delete_student():
    search_name = input("Enter name: ").strip().lower()
    for user in students:
        if user['name'].lower() == search_name:
            students.remove(user)
            print("Student deleted successfully")
            return True
    else:
        print("Student not found")
        return False
    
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
            print("Come agian later")
            break
        else:
             print("Enter a valid option")

    except ValueError:
         print("Option must be integer")

