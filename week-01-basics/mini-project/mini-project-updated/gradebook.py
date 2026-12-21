class GradeBook:
    def __init__(self):
        self.records = {}

    def has_roll(self, roll):
        return roll in self.records

    def add_record(self, record):
        if record.roll in self.records:
            return False
        self.records[record.roll] = record
        return True

    def show_all(self):
        if len(self.records) == 0:
            print("No record found\n")
            return
        for roll in self.records:
            self.records[roll].display()

    def find_by_roll(self, roll):
        if roll in self.records:
            self.records[roll].display()
        else:
            print("student not found\n")