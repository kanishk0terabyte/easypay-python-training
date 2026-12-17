# remove duplicates keeping order
nums =[4,2,7,2,4,9,1,7]
new_list=[]

for x in nums:
    if x not in new_list:
        new_list.append(x)

print("origina l: ", nums)
print("without duplicates : ",new_list)


# second largest number

arr =[10,45,23,45,89,12]
unique = list(set(arr))

if len(unique) < 2:
    print("need at least 2 different numbers")
else:
    unique.sort()
    print("second largest:",unique[-2])


# merge two dictionaries and add common keys

d1 = {"a": 10, "b": 20, "c": 5}

d2 = {"b": 15, "c": 30, "d": 25}

merged = d1.copy()


for k in d2:
    if k in merged:
        merged[k]=merged[k]+d2[k]
    else:
        merged[k]=d2[k]

print("merged :  ",merged)


# find topper from dictionary

marks = {"amit":82,"rohit":91,"pooja":76,"vikas":88}
top_name = ""
top_marks = -1

for name in marks:
    if marks[name] > top_marks:
        top_marks = marks[name]
        top_name = name

print("topper:", top_name, "-", top_marks)
