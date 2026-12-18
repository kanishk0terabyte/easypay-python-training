

students={}

def get_grade(per):
    if per>=90:
        return "A+"
    elif per>=80:
        return "A"
    elif per>=70:
        return "B"
    elif per>=60:
        return "C"
    elif per>=40:
        return "D"
    else:
        return "F"
def add_student():
    roll= input("Enter roll no: ").strip()
    if roll in students:
        print(f"{roll} alraedy exists. \n")
        return

    name = input("enter name : ").strip()
    n = int(input(" how many subjects : "))

    if n<=0:
        print(" enter at least 1 subject \n")
        return
    marks = {}
    for i in range(n):
        sub = input("subject " + str(i+1) + " name: ").strip()
        while True:
            m= float(input("marks for "+ sub + " (0-100): "))
            if m>=0 and m<=100:
                marks[sub] = m
                break
            else:
                print("marks must be between 0 and 100")
    total = sum(marks.values())
    per = total / len(marks)
    grade = get_grade(per)

    if per >=40:
        status = "pass"
    else:
        status = "fail"

    students[roll] = {
        "name":name,
        "marks":marks,
        "total":total,
        "per": round(per,2),
        "grade":grade,
        "status": status

     }
    print("student added \n")
def show_result(roll,s):
    print("\nroll no :",roll)
    print("Name :",s["name"])
    print("Marks : ")
    for sub in s["marks"]:
        print(" ", sub ,":" ,s["marks"][sub])
    print("total : ", s["total"],"/",len(s["marks"])*100)
    print("percentage : ", s["per"],"%")
    print("grade : ",s["grade"])
    print("status : ", s["status"])

def search_student():
    roll = input("enter roll no to search : ").strip()
    if roll in students:
        show_result(roll, students[roll])
    else:
        print(" student not found ")

def view_all():
    if len(students)==0:
        print("no record found ")
        return
    for roll in students:
        show_result(roll,students[roll])



while True:
    print(" Student Marks Management System ")
    print("\n1. Add Student \n2. View all students \n3. Search by roll no \n4. Exit")
    ch = input("enter choice: ").strip()

    if ch == "1":
        add_student()
    elif ch == "2":
        view_all()
    elif ch=="3":
        search_student()
    elif ch=="4":
        print("Thank you for using my system")
        break
    else:
        print("wrong choice -- try again")



