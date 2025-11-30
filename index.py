students = []
print("====Student Management System ====")
print("1. Add Student")
print("2. View Student")
print("3. Search Student")
print("4. Update Student")
print("5.  Delete Student")
print("6. Save & Exit")

while True:
    choice = input("Enter your choice: ")

    if choice not in ["1","2","3","4","5","6"]:
            print("Invalid choice. Please try again.")
            break

    elif choice == "1":
        row = []
        id = input("Enter Student Id: ")
        name = input("Enter Student Name: ")
        age = input("Enter Student Age: ")
        course = input("Enter Student Course: ")
        marks = input("Enter Student Marks: ")

        row.append(id)
        row.append(name)
        row.append(age)
        row.append(course)
        row.append(marks)

        students.append(row)

        print("Students added sucessfuly!")
    
    elif choice == "2":
        print("id\t\tName\t\tAge\t\tCourse\t\tMarks")

        for student in students:
            print(f"{student[0]}\t\t{student[1]}\t\t{student[2]}\t\t{student[3]}\t\t{student[4]}\t\t")

    elif choice == "3":
        search_name = input("Enter the name of the student to search:")
        searched_user = []
        is_found = False
        print("id\tName\tage\tCourse\tMarks")
        for student in students:
            if student[1] == search_name:
                searched_user.append(student)
                is_found = True
        if not is_found:
            print("Student not found.")
        else:
            print("Id\tName\tAge\tCourse\tMarks")
            for student in searched_user:
                print(f"{student[0]}\t{student[1]}\t{student[2]}\t{student[3]}\t{student[4]}\t")


    elif choice == "4":
        update_det = input("Enter the column for which you want to update the details:")
        update_id = input("Enter the student Id for whome you want to update the details:")
        is_found = False 
        for student in students:
            if student[0] == update_id:   
                is_found = True 
                if update_det.lower() == "name":
                    new_name = input("Enter the new name:")
                    student[1] = new_name
                elif update_det.lower() == "age":
                    new_age = input("Enter the new age:")
                    student[2] = new_age
                elif update_det.lower() == "course":
                    new_course = input("Enter the new course:")
                    student[3] = new_course
                elif update_det.lower() == "marks":
                    new_marks = input("Enter the new marks:")
                    student[4] = new_marks
                else:
                    print("Invalid detail type.")
                    break
                print("Student details updated successfully!")
                break
        if not is_found:
            print("Invalid Student Id")
    
    elif choice == "5":
        delete_id = input("Enter the student Id to delete:")
        is_found = False
        for student in students:
            if student[0] == delete_id:
                students.remove(student)
                is_found = True
                print("Student deleted successfully!")
                break
        if not is_found:
            print("Invalid Student Id.")
    
    elif choice == "6":
        print("Saving data and exiting...")
        break

    
            
    

                