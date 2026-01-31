from validators import get_non_empty_input, get_valid_roll
from file_handler import save_records

# Function to add a new student to the system
def add_student(students):
    name = get_non_empty_input("Enter Student Name: ")
    roll = get_valid_roll(students) # Check for duplicates here
    email = get_non_empty_input("Enter Email: ")
    dept = get_non_empty_input("Enter Department: ")
    
    # Create a dictionary for the student
    new_student = {"name": name, "roll": roll, "email": email, "dept": dept}
    students.append(new_student)
    
    save_records(students) # Save to the json file immediately
    print("Success! Student added to the record.")

# Function to show everyone in the list
def view_students(students):
    if not students:
        print("\nThe list is currently empty.")
        return
    
    print("\n--- Current Student List ---")
    for s in students:
        print(f"Name: {s['name']} | Roll: {s['roll']} | Email: {s['email']} | Dept: {s['dept']}")

# Function to search by name or roll
def search_student(students):
    query = get_non_empty_input("Search by Name or Roll: ").lower()
    found = False
    
    for s in students:
        # Check if the query matches name or the roll number
        if query in s['name'].lower() or query == str(s['roll']):
            print(f"Result found -> Name: {s['name']}, Roll: {s['roll']}")
            found = True
            
    if not found:
        print("No student found matching that search.")

# Function to delete a student record
def remove_student(students):
    roll_to_find = get_valid_roll(students, is_new=False)
    
    for s in students:
        if s['roll'] == roll_to_find:
            confirm = input(f"Are you sure you want to delete {s['name']}? (y/n): ").lower()
            if confirm == 'y':
                students.remove(s)
                save_records(students) # Update the file
                print("Student removed successfully.")
            return
            
    print("Could not find a student with that roll number.")