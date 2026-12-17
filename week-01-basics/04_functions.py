# simple calculator

def cal(a,b,op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "cannot divide by zero"
        return a/b
    else:
        return "invalid operator"

print("10 + 5 = ", cal(10, 5, "+"))
print("10 - 3 = ", cal(10, 3, "-"))
print("10 / 0 = ", cal(10, 0, "/"))


# temperature converter

def convert_temp(val,unit):
    if unit == "C" or unit == "c":
        
        return round((val * 9 / 5) + 32, 2)
        
    elif unit == "F" or unit == "f":
        
        return round((val - 32) * 5 / 9, 2)
        
    else:
        
        return None

print("65 C in F:", convert_temp(65, "C"))
print("88.6 F in C:", convert_temp(88.6, "F"))


# basic password strength check

def check_password(pas):
    if len(pas) < 8:
        return "weak"

    has_upper = False
    has_lower = False
    has_digit = False

    for ch in pas:
        
        if ch.isupper():
            
            has_upper = True
            
        elif ch.islower():
            
            has_lower = True
            
        elif ch.isdigit():
            
            has_digit = True

    if has_upper and has_lower and has_digit:
        return "strong"
        
    elif has_digit or has_upper:
        
        return "medium"
        
    else:
        
        return "weak"

print("kanishk--121+ ->", check_password("kanishk--121+"))
print("abc ->", check_password("abc"))
print("easypay.--568 ->", check_password("easypay.--568"))
