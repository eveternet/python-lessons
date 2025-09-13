# ===============================
# Section 11: Student Management Challenge
# ===============================

# Welcome to your Python challenge! You'll build a simple student management system
# using everything you've learned so far: dictionaries, lists, functions, loops, and input().

# CHALLENGE OVERVIEW:
# Create a program that can store and manage student information.
# Each student should have: Admin Number, Name, Email, Group Number, and GPA.

# ===============================
# Part 1: Data Storage
# ===============================
# Create a list to store all student dictionaries
# Each student will be a dictionary with these keys:
# - "admin_no": student ID (string)
# - "name": student name (string)
# - "email": student email (string)
# - "group": group number (int)
# - "gpa": grade point average (float, 0.0-4.0)

students = []  # This will hold all student dictionaries

# ===============================
# Part 2: Helper Functions
# ===============================

def display_menu():
    """Display the main menu options"""
    print("\n=== STUDENT MANAGEMENT SYSTEM ===")
    print("1. Display all students")
    print("2. Add new student")
    print("3. Sort students by Admin Number (descending)")
    print("4. Sort students by GPA (ascending)")
    print("5. Search for a student")
    print("6. Exit")
    print("9. Load sample data (for testing)")

def display_students(student_list):
    """Display all students in a formatted table"""
    if not student_list:
        print("\nNo students found!")
        return

    print("\n" + "="*80)
    print(f"{'Admin No':<12} {'Name':<20} {'Email':<25} {'Group':<8} {'GPA':<6}")
    print("="*80)
    for student in student_list:
        print(f"{student['admin_no']:<12} {student['name']:<20} {student['email']:<25} {student['group']:<8} {student['gpa']:<6.1f}")
    print("="*80)

def add_student():
    """Add a new student using input() function"""
    print("\n--- Add New Student ---")

    # Get student information using input()
    admin_no = input("Enter Admin Number: ")
    name = input("Enter Student Name: ")
    email = input("Enter Email: ")

    # Convert group to integer with error handling
    while True:
        try:
            group = int(input("Enter Group Number: "))
            break
        except ValueError:
            print("Please enter a valid number for group!")

    # Convert GPA to float with validation
    while True:
        try:
            gpa = float(input("Enter GPA (0.0-4.0): "))
            if 0.0 <= gpa <= 4.0:
                break
            else:
                print("GPA must be between 0.0 and 4.0!")
        except ValueError:
            print("Please enter a valid number for GPA!")

    # Create student dictionary and add to list
    new_student = {
        "admin_no": admin_no,
        "name": name,
        "email": email,
        "group": group,
        "gpa": gpa
    }

    students.append(new_student)
    print(f"\nStudent {name} added successfully!")

def bubble_sort_by_admin_no(student_list):
    """Sort students by admin number in descending order using bubble sort"""
    if len(student_list) <= 1:
        print("\nNeed at least 2 students to sort!")
        return student_list

    print("\n--- Bubble Sort by Admin Number (Descending) ---")
    n = len(student_list)

    # Create a copy to avoid modifying the original during sorting demonstration
    sorted_list = student_list.copy()

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            # Compare admin numbers (descending order)
            if sorted_list[j]['admin_no'] < sorted_list[j + 1]['admin_no']:
                # Swap students
                sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]
                swapped = True

        # Show progress after each pass
        print(f"\nAfter pass {i + 1}:")
        admin_nos = [student['admin_no'] for student in sorted_list]
        print("Admin Numbers:", admin_nos)

        # If no swapping occurred, the list is sorted
        if not swapped:
            break

    print("\n--- Final Sorted Result ---")
    return sorted_list

def selection_sort_by_gpa(student_list):
    """Sort students by GPA in ascending order using selection sort"""
    if len(student_list) <= 1:
        print("\nNeed at least 2 students to sort!")
        return student_list

    print("\n--- Selection Sort by GPA (Ascending) ---")
    n = len(student_list)

    # Create a copy to avoid modifying the original
    sorted_list = student_list.copy()

    for i in range(n):
        # Find the minimum GPA in remaining unsorted array
        min_idx = i
        for j in range(i + 1, n):
            if sorted_list[j]['gpa'] < sorted_list[min_idx]['gpa']:
                min_idx = j

        # Swap if minimum is not at current position
        if min_idx != i:
            sorted_list[i], sorted_list[min_idx] = sorted_list[min_idx], sorted_list[i]

        # Show progress after each pass
        print(f"\nAfter pass {i + 1}:")
        admin_nos = [student['admin_no'] for student in sorted_list]
        gpas = [student['gpa'] for student in sorted_list]
        print("Admin Numbers:", admin_nos)
        print("GPAs:", gpas)

    print("\n--- Final Sorted Result ---")
    return sorted_list

def search_student():
    """Search for a student by admin number"""
    if not students:
        print("\nNo students to search!")
        return

    search_admin = input("\nEnter Admin Number to search: ")

    for student in students:
        if student['admin_no'].lower() == search_admin.lower():
            print("\n--- Student Found ---")
            print(f"Admin No: {student['admin_no']}")
            print(f"Name: {student['name']}")
            print(f"Email: {student['email']}")
            print(f"Group: {student['group']}")
            print(f"GPA: {student['gpa']:.1f}")
            return

    print(f"\nStudent with Admin Number '{search_admin}' not found!")

def load_sample_data():
    """Load sample student data for testing (replaces the populate function)"""
    global students
    students = [
        {"admin_no": "2101252Y", "name": "Alice Johnson", "email": "alice@mail.com", "group": 1, "gpa": 2.2},
        {"admin_no": "2121613Y", "name": "Bob Smith", "email": "bob@mail.com", "group": 1, "gpa": 3.5},
        {"admin_no": "2101122A", "name": "Charlie Brown", "email": "charlie@mail.com", "group": 3, "gpa": 2.2},
        {"admin_no": "2121623Y", "name": "Diana Prince", "email": "diana@mail.com", "group": 4, "gpa": 3.8},
        {"admin_no": "2121523Y", "name": "Eve Wilson", "email": "eve@mail.com", "group": 2, "gpa": 3.1},
        {"admin_no": "2121563H", "name": "Frank Miller", "email": "frank@mail.com", "group": 2, "gpa": 3.9},
        {"admin_no": "2111025C", "name": "Grace Lee", "email": "grace@mail.com", "group": 2, "gpa": 4.0}
    ]
    print("\nSample student data loaded successfully!")

# ===============================
# Part 3: Main Program
# ===============================

def handle_sort_by_admin():
    """Handle sorting by admin number"""
    if students:
        sorted_students = bubble_sort_by_admin_no(students)
        display_students(sorted_students)
        # Make the sort permanent
        students.clear()
        students.extend(sorted_students)
    else:
        print("\nNo students to sort!")

def handle_sort_by_gpa():
    """Handle sorting by GPA"""
    if students:
        sorted_students = selection_sort_by_gpa(students)
        display_students(sorted_students)
        # Make the sort permanent
        students.clear()
        students.extend(sorted_students)
    else:
        print("\nNo students to sort!")

def process_menu_choice(choice):
    """Process the user's menu choice"""
    if choice == "1":
        display_students(students)
    elif choice == "2":
        add_student()
    elif choice == "3":
        handle_sort_by_admin()
    elif choice == "4":
        handle_sort_by_gpa()
    elif choice == "5":
        search_student()
    elif choice == "6":
        return False  # Signal to exit
    elif choice == "9":
        load_sample_data()
    else:
        print("\nInvalid choice! Please enter a number from 1-6 or 9.")
    
    return True  # Continue running

def main():
    """Main program loop"""
    print("Welcome to the Student Management System!")
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-6, 9): ")
        
        # Process the choice and check if we should continue
        should_continue = process_menu_choice(choice)
        
        if not should_continue:
            print("\nThank you for using the Student Management System!")
            break
        
        # Wait for user before showing menu again
        input("\nPress Enter to continue...")

# ===============================
# Challenge Instructions
# ===============================

"""
YOUR CHALLENGE:

1. Run this program and test all the features
2. Try adding your own students using option 2
3. Test the sorting functions with option 9 (load sample data) first
4. Understand how bubble sort and selection sort work by watching the output
5. Try searching for students

BONUS CHALLENGES:
1. Add a feature to delete a student
2. Add validation to prevent duplicate admin numbers
3. Add a feature to update student information
4. Create a function to calculate the average GPA of all students
5. Add a feature to filter students by group number

WHAT YOU'LL LEARN:
- How to use input() to get user data
- Working with lists of dictionaries
- Implementing sorting algorithms
- Creating menu-driven programs
- Error handling with try/except
- Function organization and modularity

Remember: This uses only functions, dictionaries,
lists, loops, and the input() function you've learned so far.
"""

# Run the program
main()
