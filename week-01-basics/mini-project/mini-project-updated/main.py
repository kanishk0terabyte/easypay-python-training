from student_data import StudentRecord
from gradebook import GradeBook

def create_student(gb):
    roll = input("enter roll no : ").strip()
    if roll == "":
        print("roll no cannot be empty\n")
        return None
    if gb.has_roll(roll):
        print(f"{roll} already exists\n")
        return None

    name = input("enter name : ").strip()
    if name == "":
        print("Name cannot be empty\n")
        return None

    try:

        n = int(input("how many subjects : "))

    except ValueError:
        
        print("please enter a valid number\n")
        return None

    if n <= 0:
        print("enter at least 1 subject\n")
        return None

    marks = {}
    for i in range(n):
        while True:
            try:
                sub = input("subject " +str(i+ 1) +" name : ").strip()
                if sub == "" or not sub.replace(" ","").isalpha():
                  raise ValueError("plaese enter valid subject name ")
                if sub in marks:
                  raise ValueError("this suject is already added")
                break
            except ValueError as e:
                print(e)

        while True:
            try:
                m = float(input("marks for " + sub + " (0-100) : "))
                if m >= 0 and m <= 100:
                    marks[sub] = m
                    break
                else:
                    print("marks must be between 0 and 100")
            except ValueError:
                print("Please enter a valid number")

    return StudentRecord(roll, name, marks)

def run():
    gb = GradeBook()

    while True:
        print("\nStudent Marks Management System")
        print("1. add student\n2. view all students\n3. search by roll no\n4. Exit")
        ch = input("enter choice : ").strip()

        if ch == "1":
            rec = create_student(gb)
            if rec is not None:
                gb.add_record(rec)
                print("student added\n")
        elif ch == "2":
            gb.show_all()
        elif ch == "3":
            roll = input("Enter roll no to search: ").strip()
            gb.find_by_roll(roll)
        elif ch == "4":
            print("thank you for using my system")
            break
        else:
            print("wrong choice -- try again")

if __name__ == "__main__":
    run()
