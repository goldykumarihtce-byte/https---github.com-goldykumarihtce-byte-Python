from Source.Student_details.data_store import Load_data,save_data

def Update_student_record():
    id=input("\nEnter student id to update:")
    students=Load_data()
    found=False
    for student in students:
        if student["id"] ==id:
            print("\nStudent found ")


            student["name"] = input("\nEnter new name:")
            student["address"] = input("Enter new address:")

            print("\n~~~~Student record updated successfully~~~~\n")
            save_data(students)
            return
            
    if not found:
        print("Student Id not found")