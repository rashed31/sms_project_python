from data_store import students_dic, find_student, DEFAULT_MESSAGE, get_student_identity

# FUNCTION: Delete student
def delete_student():
    student_id = input("Enter Student ID to delete: ").strip()
    student = find_student(student_id)

    if student is None:
        print(DEFAULT_MESSAGE)
        return

    students_dic.remove(student)
    print("Student deleted successfully!")