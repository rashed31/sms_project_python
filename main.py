from add_student import add_student
from search_student import search_student
from update_marks import update_marks
from delete_student import delete_student
from display_student import display_students
from show_departments import show_departments
from generate_report import generate_report         



# MAIN FUNCTION: Menu-driven program
def main():
    while True:
        print("\n" + "=" * 35)
        print("   STUDENT MANAGEMENT SYSTEM")
        print("=" * 35)
        print("1. Add Student")
        print("2. Search Student")
        print("3. Update Marks")
        print("4. Delete Student")
        print("5. Display All Students")
        print("6. Show Departments")
        print("7. Generate Report")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            update_marks()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            display_students()
        elif choice == "6":
            show_departments()
        elif choice == "7":
            generate_report()
        elif choice == "0":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid option. Please try again.")


# Start the program
if __name__ == "__main__":
    main()