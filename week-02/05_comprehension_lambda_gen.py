from functools import reduce


# list & dict comprehensions

def comprehensions():

    raw = input("Enter numbers : ").strip()
    nums = []
    for x in raw.split():
        try:
            nums.append(int(x))
        except ValueError:
            print(f"skipping invalid value: {x}")

    if not nums:
        nums = [10, 15, 20, 25, 30]
        print("using default numbers :", nums)

    evens = [x for x in nums if x % 2 == 0]

    squares = [x * x for x in nums]

    print("even numbers : ", evens)
    print("squares: ",squares)

    marks = {}
    try:
        n = int(input("\nhow many students for pass/fail dict : ").strip())
    except ValueError:
        n = 0

    for i in range(n):
        while True:
            try:
              roll_no = int(input(f"Student {i + 1} roll no. : ").strip())
              break
            except ValueError:
              print("enter valid roll no. ")
        while True:
            try:
              score = float(input(f"marks for {roll_no}: ").strip())
              marks[roll_no] = score
              break
            except ValueError:
              print("invalid marks try agin")

    result = {k: ("Pass" if v >= 40 else "Fail") for k, v in marks.items()}
    print("Result dict:", result)
    return nums

# lambda, map, filter,reduce & sort

def lambda_hof_demo(nums):
    
    try:
        factor = float(input("enter multiplier for map : ").strip())
    except ValueError:
        factor = 2.0

    scaled = list(map(lambda x: x * factor, nums))

    try:
        limit = float(input("filter numbers greater than : ").strip())
    except ValueError:
        limit = 15.0

    filtered = list(filter(lambda x: x > limit, nums))
    total = reduce(lambda a, b: a + b, nums)

    print("scaled : ",scaled)
    print("filtered : ",filtered)
    print("sum using reduce : ",total)

    items = []
    try:
        k = int(input("\nhow many pairs to sort : ").strip())
    except ValueError:
        print("please enter correct input")

    for i in range(k):
        while True:

           item = input(f"Item {i + 1} name: ").strip()
           if item and not item.isdigit():
               break
           print("enter a valid item name")
        while True:
            try:
              price = float(input(f"Price for {item}: ").strip())
              items.append((item, price))
              break
            except ValueError:
               print("Invalid price, skipped.")

    if items:
        sorted_items = sorted(items, key=lambda pair: pair[1])
        print("Sorted by price:", sorted_items)

# iterator & generator

def iterator_and_generator():
  
    raw_words = input("enter words : ").strip()
    words = [w.strip() for w in raw_words.split(" ") if w.strip()]
    
    if not words:

        words =["python","oop","backend"]

    
    it = iter(words)
    
    print("first word using next():", next(it))
    
    print("second word using next():", next(it))

    try:
        max_val = int(input("\nGenerate even numbers up to: ").strip())
    except ValueError:
        max_val = 10

    def even_generator(n):
        for i in range(2, n + 1, 2):
            yield i

    print("Generated evens:", list(even_generator(max_val)))


if __name__ == "__main__":
    numbers = comprehensions()
    lambda_hof_demo(numbers)
    iterator_and_generator()