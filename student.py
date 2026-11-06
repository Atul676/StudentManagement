students_db = []

def add_student(student_id, name, grade):
    for student in students_db:
        if student['id'] == student_id:
            print(f"Error: Student ID {student_id} already exists!")
            return False
            
    new_student = {
        'id': student_id,
        'name': name,
        'grade': grade
    }
    
    students_db.append(new_student)
    print(f"Student {name} added successfully!")
    return True

def display_students():
    if not students_db:
        print("No student records found.")
        return

    print("\n--- Student Records ---")
    for student in students_db:
        print(f"ID: {student['id']} , Name: {student['name']} , Grade: {student['grade']}")
    print("-----------------------")

def search_student(student_id):
    for student in students_db:
        if student['id'] == student_id:
            print("\nStudent Found:")
            print(f"ID: {student['id']}\nName: {student['name']}\nGrade: {student['grade']}")
            return student
            
    print(f"Student with ID '{student_id}' not found.")
    return None

def delete_student(student_id):
    for student in students_db:
        if student['id'] == student_id:
            students_db.remove(student)
            print(f"Student with ID {student_id} deleted successfully!")
            return True
            
    print(f"Student with ID '{student_id}' not found.")
    return False



