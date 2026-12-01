

# ==========================================
# PROJECT: STUDENT MANAGEMENT SYSTEM
# Concepts: List, Tuple, Set, Dictionary, Function
# ==========================================

# LIST: Store multiple student records
students_dic = [
    {
        "id": "S101",
        "name": "Rahim",
        "age": 21,
        "department": "CSE",
        "marks": 85
    },
    {
        "id": "S102",
        "name": "Nadia",
        "age": 22,
        "department": "EEE",
        "marks": 92
    },
    {
        "id": "S103",
        "name": "Karim",
        "age": 21,
        "department": "CSE",
        "marks": 88
    },
    {
        "id": "S104",
        "name": "Nayeem",
        "age": 28,
        "department": "CSE",
        "marks": 89
    },
    {
        "id": "S105",
        "name": "Rokan",
        "age": 28,
        "department": "CSE",
        "marks": 90
    }
]

# Fixed message for missing data
DEFAULT_MESSAGE = "Data Not Available"

# FUNCTION: Find student by ID
def find_student(student_id):
    for student in students_dic:
        if student["id"].lower() == student_id.lower():
            return student

    return None

# FUNCTION + TUPLE: Return fixed identity information
def get_student_identity(student):
    return (student["id"], student["name"])