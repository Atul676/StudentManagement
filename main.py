import student
print("Welcome to Student Management System")
while True:
    print("Student Management System")
    print("1. Add a Student")
    print("2. Display All Students")
    print("3. Search for a Student")
    print("4. Delete a Student")
    print("5. Exit")
    
    choice = int(input("Enter your choice (1-5): ")) 
    
    if choice == 1:
        student_id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ").strip()
        grade = input("Enter Student Grade: ").strip()
        
        student.add_student(student_id, name, grade)
            
    elif choice == 2:
        student.display_students()
        
    elif choice == 3:
        student_id = int(input("Enter Student ID to search: "))
        student.search_student(student_id)
    
    elif choice == 4:         
        student_id = int(input("Enter Student ID to delete: "))
        student.delete_student(student_id) 
        
    elif choice == 5:
        print("Exiting the program. Goodbye!")
        break
        
    else:
        print("Invalid choice! Please enter a number between 1 and 5.")

