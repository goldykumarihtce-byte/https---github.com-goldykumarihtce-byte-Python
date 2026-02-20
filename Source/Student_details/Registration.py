from Source.Student_details.data_store import Load_data,save_data
from uuid import uuid4

def Registration():
    students=Load_data()
    data={}
    data["id"]= uuid4().hex[:4]

    data["name"]=input("\nPlease enter your name:")
    if data["name"].strip()=="":
        print("Name cannot be empty!")
        return

    elif not data["name"].isalpha():
        print("Name should be contain only alphabet")    
        return
       
    
    data["address"]=input("Please enter your address:")
    if data["address"].strip()=="":
        print("Address cannot be empty!")
        return

    
    students.append(data)
    save_data(students)

    print("\n******Registration Successfully****\n")
