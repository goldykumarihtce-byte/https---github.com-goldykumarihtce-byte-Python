from Source.Student_details.data_store import Load_data, save_data

def View_student_record():
    students=Load_data()

    if students:
        print("\n-----Student Records-------\n")
        for i in students:
           print(f"""
                ID :{i["id"]}
                Name :{i["name"]}
                Address :{i["address"]}
                 """)

    else:
        print("not found")
