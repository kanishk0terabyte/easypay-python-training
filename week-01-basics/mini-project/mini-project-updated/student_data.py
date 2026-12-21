class studentrecord:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks

    def calc_total(self):
        return sum(self.marks.values())

    def calc_percentage(self):
        per = self.calc_total() / len(self.marks)
        return round(per, 2)

    def calc_grade(self):
        per = self.calc_total() / len(self.marks)
        if per >= 90:
            return "A+"
        elif per >= 80:
            return "A"
        elif per >= 70:
            return "B"
        elif per >= 60:
            return "C"
        elif per >= 40:
            return "D"
        else:
            return "F"

    def get_status(self):
        per = self.calc_total() / len(self.marks)
        if per >= 40:
            return "Pass"
        else:
            return "Fail"

    def display(self):
        print("\nroll no : ",self.roll)
        print("name : ",self.name)
        print("marks : ")
        for sub in self.marks:
            print(" ", sub, ":", self.marks[sub])
        print("total : ", self.calc_total(), "/", len(self.marks) * 100)
        print("percentage : ", self.calc_percentage(), "%")
        print("grade : ", self.calc_grade())
        print("status : ", self.get_status())
        