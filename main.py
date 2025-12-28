import sys
import storage, roster, grades, analytics

# Load existing data
students, gradebook = storage.load_data()

def main():
    while True:
        print("\n=== INSTRUCTOR DASHBOARD ===")
        print("1. Add New Student")
        print("2. Enter Student Grades (Midterm, Project, Final)")
        print("3. View Performance Report")
        print("4. Save and Exit")
        
        choice = input("Select an option: ")
        
        if choice == "1":
            s_id = input("Student ID: ")
            name = input("Student Name: ")
            roster.add_student(students, s_id, name)
            print("Student added to roster.")
            
        elif choice == "2":
            s_id = input("Enter Student ID to grade: ")
            # Basic validation
            m = float(input("Midterm Score (30%): "))
            p = float(input("Project Score (30%): "))
            f = float(input("Final Score (40%): "))
            
            grades.add_grade_record(gradebook, s_id, m, p, f)
            print("Grades recorded and weighted score calculated.")
            
        elif choice == "3":
            print("\n--- STUDENT REPORT CARD ---")
            for s in students:
                s_id = s["id"]
                if s_id in gradebook:
                    data = gradebook[s_id]
                    avg = data["total"]
                    letter = analytics.get_letter_grade(avg)
                    print(f"ID: {s_id} | Name: {s['name']} | Score: {avg:.2f} | Grade: {letter}")
                else:
                    print(f"ID: {s_id} | Name: {s['name']} | No grades recorded yet.")
                
        elif choice == "4":
            storage.save_data(students, gradebook)
            print("All data saved. Goodbye!")
            sys.exit()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()