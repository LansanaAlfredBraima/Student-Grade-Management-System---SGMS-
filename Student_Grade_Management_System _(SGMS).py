students = {}

while True:
    print("\n========== OPTIONS ==========")
    print("1. Add new student")
    print("2. Add grades for student")
    print("3. View student report")
    print("4. Save report to file")
    print("5. Exit")

    choice = input("Enter choice: ")

    try:
        choice = int(choice)

        if choice == 1:
            student_name = input("Enter student name: ")
            if student_name not in students:
                students[student_name] = {}
                print("Student added successfully.")
            else:
                print("Student already exists.")

        elif choice == 2:
            student_name = input("Enter student name: ")
            if student_name in students:
                subject = input("Enter subject name: ")
                score = input("Enter score: ")
                try:
                    score = int(score)
                    if 0 <= score <= 100:
                        students[student_name][subject] = score
                        print("Score recorded.")
                    else:
                        print("Score must be between 0 and 100.")
                except ValueError:
                    print("Invalid score input.")
            else:
                print("Student not found.")

        elif choice == 3:
            student_name = input("Enter student name: ")
            if student_name in students:
                subjects = students[student_name]
                if subjects:
                    total_score = sum(subjects.values())
                    average = total_score / len(subjects)
                    for subject, score in subjects.items():
                        print(f"{subject}: {score}")
                    status = "Pass" if average >= 50 else "Fail"
                    print(f"Average: {average:.2f} - Status: {status}")
                else:
                    print("No grades recorded for this student.")
            else:
                print("Student not found.")

        elif choice == 4:
            filename = input("Enter file name to save report: ")
            with open(filename, 'w') as file:
                for student, subjects in students.items():
                    file.write(f"Student: {student}\n")
                    total_score = sum(subjects.values()) if subjects else 0
                    average = total_score / len(subjects) if subjects else 0
                    status = "Pass" if average >= 50 else "Fail"
                    for subject, score in subjects.items():
                        file.write(f"{subject}: {score}\n")
                    file.write(f"Average: {average:.2f} - Status: {status}\n\n")
            print("Report saved.")

        elif choice == 5:
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")

    except ValueError:
        print("Please enter a number for option choice.")
