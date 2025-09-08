"""
Below is a simple app that captures student names and assigns them to a group
for victoria university.

How it works:
- students enter name, university_id, phone number, course, email
- the app randomly assigns them to a group 
- app can also list and show total available students
"""

import random

name = "Information Security"
group_id = id = name.split(" ")[0] + "_" + str(random.randint(100000, 999999))

students = [{
            "name": "Kaguta Museveni",
            "university_id": "1234567890",
            "phone_number": "1234567890",
            "course": "Computer Science",
            "email": "kaguta.museveni@example.com",
            "group_id": group_id

            },
            {
    "name": "Jeff Hinton",
    "university_id": "1234567890",
    "phone_number": "1234567890",
    "course": "Deep Learning",
    "email": "jeff.hinton@example.com",
    "group_id": group_id
},
    {
        "name": "Andrew Ng",
        "university_id": "1234567890",
        "phone_number": "1234567890",
        "course": "Machine Learning",
        "email": "andrew.ng@example.com",
        "group_id": group_id
}]


def add_student():
    print("================================================")
    print("Add a student")
    print("================================================")
    name = input("Name: ")
    university_id = input("University ID: ")
    phone_number = input("Phone Number: ")
    course = input("Course: ")
    email = input("Email: ")
    print("================================================")
    print(f"Name: {name}")
    print(f"University ID: {university_id}")
    print(f"Phone Number: {phone_number}")
    print(f"Course: {course}")
    print(f"Email: {email}")
    print("================================================")
    
    students.append({
        "name": name,
        "university_id": university_id,
        "phone_number": phone_number,
        "course": course,
        "email": email
    })
    print("Student added successfully")
    print("================================================")
    print("Student added successfully")


def list_students():
    print("================================================")
    print("List all students")
    print("================================================")
    for student in students:
        print(f"Name: {student['name']}")
        print(f"University ID: {student['university_id']}")
        print(f"Phone Number: {student['phone_number']}")
        print(f"Course: {student['course']}")
        print(f"Email: {student['email']}")
        print("================================================")


def show_total_students():
    print("================================================")
    print("Show total available students")
    print("================================================")
    print(f"Total students: {len(students)}")
    print("================================================")


def exit():
    print("================================================")
    print("Exiting the app")
    print("================================================")
    exit()


def clear_students():
    print("================================================")
    print("Clearing all students")
    print("================================================")
    students.clear()
    print("================================================")
    print("All students cleared")
    print("================================================")


def main():
    print("👋🏻 Welcome to victoria university group assigner")
    print("================================================")
    print("Choose an option:")
    print("1. Add a student")
    print("2. List all students")
    print("3. Show total available students")
    print("4. Exit")
    print("================================================")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        list_students()
    elif choice == "3":
        show_total_students()
    elif choice == "4":
        exit()
    else:
        print("Invalid choice")


main()
