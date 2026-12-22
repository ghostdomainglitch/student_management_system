
import json
DATABASE_FILE = "students.json"
def load_student():
    try:
        with open(DATABASE_FILE, "r") as file:
            data = json.load(file)
        if isinstance(data, list):
            return data
        else:
            print("Invalid database structure. Starting with an empty database.")
            return []
    except json.JSONDecodeError:
        print("Starting with an empty database due to invalid json content")
        return []
    except FileNotFoundError:
        print("Student database not found. Starting with an empty database.")
        return []

students = load_student()

def save_students():
    with open(DATABASE_FILE, "w") as file:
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

def find_student(search_name):
    search_name = search_name.strip().lower()
    for user in students:
        if user['name'].lower() == search_name:
            return user
    
    return None

def search_students():
    search_name = input("Enter name: ").strip().lower()
    student = find_student(search_name)

    if student:
        print(f"Name: {student['name']}")
        print(f"Age: {student['age']}")
        print(f"Course: {student['course']}")
            
    else:
        print("Student not found")

def update_student():
    search_name = input("Enter name: ").strip().lower()
    student = find_student(search_name)
    if student:
        new_course = input("Enter a new course: ")
        student['course'] = new_course
        print("student course updated successfully")
        while True:
            try:
                new_age = int(input("Enter a new age: "))
                if new_age <= 0:
                    print("Age cant be less than 1")
                    continue
                else:
                    print("Student age updated succesfully")
                    student['age'] = new_age
                    break
            except ValueError:
                print("Enter a valid age")
        
        return True
        
    else:
        print("Student not found")
        return False
    
def delete_student():
    search_name = input("Enter name: ").strip().lower()
    student = find_student(search_name)

    if student:
        students.remove(student)
        print("Student deleted successfully")
        return True
    else:
        print("Student not found")
        return False

