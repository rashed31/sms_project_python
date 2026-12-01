from data_store import students_dic, find_student, DEFAULT_MESSAGE, get_student_identity

# FUNCTION: Search student
def search_student():
    student_id = input("Enter Student ID to search: ").strip()
    student = find_student(student_id)

    if student is None:
        print(DEFAULT_MESSAGE)
        return

    identity = get_student_identity(student)

    print("\n--- Student Found ---")
    print("ID:", identity[0])
    print("Name:", identity[1])
    print("Age:", student.get("age", DEFAULT_MESSAGE))
    print("Department:",
          student.get("department", DEFAULT_MESSAGE))
    print("Marks:", student.get("marks", DEFAULT_MESSAGE))