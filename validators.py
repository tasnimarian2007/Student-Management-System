# This function makes sure the user doesn't leave an input blank
def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        # Error message if they just press enter
        print("Error: You can't leave this empty. Please try again.")

# This one checks if the roll number is a number and not a duplicate
def get_valid_roll(existing_students, is_new=True):
    while True:
        try:
            # Get the input as a string first
            user_input = get_non_empty_input("Enter Roll Number: ")
            roll = int(user_input) # Try to turn it into an integer
            
            if is_new:
                # Check if this roll number is already in our list
                for student in existing_students:
                    if student['roll'] == roll:
                        print(f"Error: Roll {roll} is already taken!")
                        break # Go back to the start of the while loop
                else:
                    return roll # If the loop finishes without finding a match
            else:
                return roll # If we are just searching/removing
        except ValueError:
            # This happens if they type letters instead of numbers
            print("Error: Please enter a valid number for the Roll.")