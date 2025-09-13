# ===============================
# Section 11: Student Management Challenge - SOLUTION
# ===============================

# This is a complete solution with all bonus features implemented
# Study this if you get stuck or want to see advanced implementations

students = []

def display_menu():
    """Display the main menu options"""
    print("\n=== STUDENT MANAGEMENT SYSTEM ===")
    print("1. Display all students")
    print("2. Add new student")
    print("3. Sort students by Admin Number (descending)")
    print("4. Sort students by GPA (ascending)")
    print("5. Search for a student")
    print("6. Delete a student")
    print("7. Update student information")
    print("8. Calculate average GPA")
    print("9. Filter students by group")
    print("10. Exit")
    print("99. Load sample data (for testing)")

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

def get_valid_admin_no(prompt, check_duplicate=True):
    """Get a valid admin number with duplicate checking"""
    while True:
        admin_no = input(prompt).strip()
        if not admin_no:
            print("Admin number cannot be empty!")
            continue

        if check_duplicate:
            # Check for duplicates
            for student in students:
                if student['admin_no'].lower() == admin_no.lower():
                    print("Admin number already exists! Please enter a different one.")
                    break
            else:
                return admin_no  # No duplicate found
        else:
            return admin_no

def get_valid_gpa():
    """Get a valid GPA between 0.0 and 4.0"""
    while True:
        try:
            gpa = float(input("Enter GPA (0.0-4.0): "))
            if 0.0 <= gpa <= 4.0:
                return gpa
            else:
                print("GPA must be between 0.0 and 4.0!")
        except ValueError:
            print("Please enter a valid number for GPA!")

def get_valid_group():
    """Get a valid group number"""
    while True:
        try:
            group = int(input("Enter Group Number: "))
            if group > 0:
                return group
            else:
                print("Group number must be positive!")
        except ValueError:
            print("Please enter a valid number for group!")

def add_student():
    """Add a new student with duplicate checking"""
    print("\n--- Add New Student ---")

    admin_no = get_valid_admin_no("Enter Admin Number: ")

    name = input("Enter Student Name: ").strip()
    while not name:
        name = input("Name cannot be empty! Enter Student Name: ").strip()

    email = input("Enter Email: ").strip()
    while not email or "@" not in email:
        email = input("Please enter a valid email: ").strip()

    group = get_valid_group()
    gpa = get_valid_gpa()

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
    sorted_list = student_list.copy()

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if sorted_list[j]['admin_no'] < sorted_list[j + 1]['admin_no']:
                sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]
                swapped = True

        print(f"\nAfter pass {i + 1}:")
        admin_nos = [student['admin_no'] for student in sorted_list]
        print("Admin Numbers:", admin_nos)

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
    sorted_list = student_list.copy()

    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if sorted_list[j]['gpa'] < sorted_list[min_idx]['gpa']:
                min_idx = j

        if min_idx != i:
            sorted_list[i], sorted_list[min_idx] = sorted_list[min_idx], sorted_list[i]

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
        return None

    search_admin = input("\nEnter Admin Number to search: ").strip()

    for i, student in enumerate(students):
        if student['admin_no'].lower() == search_admin.lower():
            print("\n--- Student Found ---")
            print(f"Admin No: {student['admin_no']}")
            print(f"Name: {student['name']}")
            print(f"Email: {student['email']}")
            print(f"Group: {student['group']}")
            print(f"GPA: {student['gpa']:.1f}")
            return i

    print(f"\nStudent with Admin Number '{search_admin}' not found!")
    return None

def delete_student():
    """Delete a student from the system"""
    if not students:
        print("\nNo students to delete!")
        return

    print("\n--- Delete Student ---")
    student_idx = search_student()

    if student_idx is not None:
        student_name = students[student_idx]['name']
        confirm = input(f"\nAre you sure you want to delete {student_name}? (y/n): ")

        if confirm.lower() == 'y':
            deleted_student = students.pop(student_idx)
            print(f"\nStudent {deleted_student['name']} deleted successfully!")
        else:
            print("\nDeletion cancelled.")

def update_student():
    """Update student information"""
    if not students:
        print("\nNo students to update!")
        return

    print("\n--- Update Student ---")
    student_idx = search_student()

    if student_idx is not None:
        student = students[student_idx]
        print("\nLeave blank to keep current value:")

        # Update name
        new_name = input(f"Name ({student['name']}): ").strip()
        if new_name:
            student['name'] = new_name

        # Update email
        new_email = input(f"Email ({student['email']}): ").strip()
        if new_email:
            if "@" in new_email:
                student['email'] = new_email
            else:
                print("Invalid email format, keeping current email.")

        # Update group
        new_group = input(f"Group ({student['group']}): ").strip()
        if new_group:
            try:
                group_num = int(new_group)
                if group_num > 0:
                    student['group'] = group_num
                else:
                    print("Invalid group number, keeping current group.")
            except ValueError:
                print("Invalid group number, keeping current group.")

        # Update GPA
        new_gpa = input(f"GPA ({student['gpa']:.1f}): ").strip()
        if new_gpa:
            try:
                gpa_val = float(new_gpa)
                if 0.0 <= gpa_val <= 4.0:
                    student['gpa'] = gpa_val
                else:
                    print("GPA out of range (0.0-4.0), keeping current GPA.")
            except ValueError:
                print("Invalid GPA format, keeping current GPA.")

        print(f"\nStudent {student['name']} updated successfully!")

def calculate_average_gpa():
    """Calculate and display the average GPA of all students"""
    if not students:
        print("\nNo students found!")
        return

    total_gpa = sum(student['gpa'] for student in students)
    average_gpa = total_gpa / len(students)

    print("\n--- GPA Statistics ---")
    print(f"Total Students: {len(students)}")
    print(f"Average GPA: {average_gpa:.2f}")

    # Find highest and lowest GPA
    highest_gpa = max(students, key=lambda x: x['gpa'])
    lowest_gpa = min(students, key=lambda x: x['gpa'])

    print(f"Highest GPA: {highest_gpa['gpa']:.1f} ({highest_gpa['name']})")
    print(f"Lowest GPA: {lowest_gpa['gpa']:.1f} ({lowest_gpa['name']})")

def filter_by_group():
    """Filter and display students by group number"""
    if not students:
        print("\nNo students found!")
        return

    try:
        target_group = int(input("\nEnter group number to filter: "))
        filtered_students = [student for student in students if student['group'] == target_group]

        if filtered_students:
            print(f"\n--- Students in Group {target_group} ---")
            display_students(filtered_students)
        else:
            print(f"\nNo students found in group {target_group}!")

    except ValueError:
        print("Please enter a valid group number!")

def load_sample_data():
    """Load sample student data for testing"""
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

def handle_sort_by_admin():
    """Handle sorting by admin number"""
    if students:
        sorted_students = bubble_sort_by_admin_no(students)
        display_students(sorted_students)
        students.clear()
        students.extend(sorted_students)
    else:
        print("\nNo students to sort!")

def handle_sort_by_gpa():
    """Handle sorting by GPA"""
    if students:
        sorted_students = selection_sort_by_gpa(students)
        display_students(sorted_students)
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
        delete_student()
    elif choice == "7":
        update_student()
    elif choice == "8":
        calculate_average_gpa()
    elif choice == "9":
        filter_by_group()
    elif choice == "10":
        return False  # Signal to exit
    elif choice == "99":
        load_sample_data()
    else:
        print("\nInvalid choice! Please try again.")
    
    return True  # Continue running

def main():
    """Main program loop"""
    print("Welcome to the Student Management System - COMPLETE SOLUTION!")
    
    while True:
        display_menu()
        choice = input("\nEnter your choice: ")
        
        # Process the choice and check if we should continue
        should_continue = process_menu_choice(choice)
        
        if not should_continue:
            print("\nThank you for using the Student Management System!")
            break
        
        input("\nPress Enter to continue...")

main()
