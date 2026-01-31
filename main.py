from operations import add_student, view_students, search_student, remove_student
from file_handler import load_records

def main():
    # Welcome message from the assignment requirement
    print("Welcome to the Student Record Management System!")
    print("Loading student records... Done!") #
    
    # Load whatever data we have saved
    student_list = load_records()

    while True:
        # Drawing the menu as shown in the sample
        print("\n========== MENU ==========")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Remove Student")
        print("5. Exit")
        print("==========================")
        
        user_choice = input("Enter your choice: ")
        
        if user_choice == '1':
            add_student(student_list)
        elif user_choice == '2':
            view_students(student_list)
        elif user_choice == '3':
            search_student(student_list)
        elif user_choice == '4':
            remove_student(student_list)
        elif user_choice == '5':
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("That's not a valid option. Please pick 1-5.")

if __name__ == "__main__":
    main()