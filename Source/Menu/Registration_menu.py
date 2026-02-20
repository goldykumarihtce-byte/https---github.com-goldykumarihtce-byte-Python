from Source.Student_details.Registration import Registration
from Source.Student_details.Search_student import Search_student
from Source.Student_details.Update_student_record import Update_student_record
from Source.Student_details.Delete_student import Delete_student
from Source.Student_details.View_student_record import View_student_record



def menu_function():
    while True:
        print("\n1. Student Registration")
        print("2. Search student")
        print("3. Updata Student Record")
        print("4. Delete Student")
        print("5. View Student Records")
        print("6. Exit")


        option=int(input("Please select any option:"))
    

        if option==1:
            Registration()

        elif option==2:
            Search_student() 

        elif option==3:
            Update_student_record()

        elif option==4:
            Delete_student()

        elif option==5:
            View_student_record()

        elif option==6:
            print("Exit")
            break

        else:
            print("Sorry, Invalid")                
    