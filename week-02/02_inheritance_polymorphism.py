from abc import ABC , abstractmethod

# abstraction  + hierarchical inheritance + ppolymorphism


class notification(ABC):
    def __init__(self, receiver,message):
        self.receiver = receiver
        self.message = message

    @abstractmethod
    def send(self):
        pass
    def preview(self):
        print(f"to {self.receiver} : {self.message}")

class email_alert(notification):
    def send(self):
        print(f"email send to {self.receiver} -> {self.message}")

class SMS_alert(notification):
    def send(self):
        print(f"[SMS] send to {self.receiver} -> {self.message}")

class whatsapp_massage(notification):
    def send(self):
        print(f"[whatsapp] sent to {self.receiver} -> {self.message}")

# multilevel inheritance using super()

class staff:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    def show_info(self):
        print("Id ",self.emp_id, "\nName ",self.name)


class devloper(staff):
    def __init__(self ,name,emp_id, language):
        super().__init__(name,emp_id)
        self.language=language

    def show_info(self):
        super().show_info()
        print("role: devloper \nlanguage :",self.language)

class techlead(devloper):
    def __init__(self, name, emp_id, language, team_size):
        super().__init__(name,emp_id,language)
        self.team_size = team_size 

    def show_info(self):
        super().show_info()
        print("level : tech lead \nteam size : ",self.team_size)

def get_non_empty(prompt):
    while True:
        val = input(prompt).strip()
        if val != "":
            return val
        print("input cannot be empty")


def get_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("enter a valid number")



if __name__ == "__main__":
    alerts = []
    count = get_int("how many alerts to send : ")

    for i in range(count):
        print(f"\nAlert {i + 1}:")
        mode = input("Type (email / sms / whatsapp): ").strip().lower()
        receiver = get_non_empty("Receiver: ")
        message = get_non_empty("Message: ")

        if mode == "email":
            alerts.append(email_alert(receiver, message))
        elif mode == "sms":
            alerts.append(SMS_alert(receiver, message))
        elif mode == "whatsapp":
            alerts.append(whatsapp_massage(receiver, message))
        else:
            print("Unknown type, skipping.")

    for a in alerts:
        a.send()

    print("\nmultilevel inheritance ...\n")
    name = get_non_empty("enter staff name : ")
    emp_id = get_int("enter emp id : ")
    language = get_non_empty("enter language : ")
    team_size = get_int("enter team size : ")

    lead = techlead(name, emp_id, language, team_size)
    
    lead.show_info()