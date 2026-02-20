from Source.Student_details.data_store import Load_data, save_data
def Delete_student():
    students=Load_data()
    s_name=(input("\nPlease Enter student Name:"))
    found=False

    print("\n----Delete Record----\n")
    for s in students:
        if s["name"] ==s_name:
            students.remove(s)
            save_data(students)
            print("student delete successfully")
            found=True
            break
        

    if not found:
        print("Student name not found")    