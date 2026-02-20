from Source.Student_details.data_store import Load_data,save_data
def Search_student():
    students=Load_data()
    search=(input("\nPlease enter name:"))
    found=False
    for s in students:
        if search==s["name"]:
            print(s)
            found=True
            break
    if not found:
        print("Student name not found")







































