# reverse string and check palindrome

text = input("Enter a string: ")
temp = text.lower().replace(" ", "")
rev = ""

for ch in temp:
    rev = ch + rev

print("reversed : ",rev)
if temp == rev:
    print("palindrome")
else:
    print("not a palindrome")


# count vowels and consonants

s = input("enter a sentence: ")
vowels = "aeiouAEIOU"
v = 0
c = 0

for ch in s:
    if ch.isalpha():
        if ch in vowels:
            v += 1
        else:
            c += 1

print("vowels : ",v)
print("consonants : ",c)


# word frequency count

line = input("enter a sentence: ")
words = line.lower().split()
freq = {}

for w in words:
    w = w.strip(".,!?")
    if w in freq:
        freq[w] += 1
    else:
        freq[w] = 1

print(freq)


# anagram check
s1 = input("first string: ").lower().replace(" ", "")
s2 = input("second string: ").lower().replace(" ", "")

if sorted(s1) == sorted(s2):
    print("anagram ")
else:
    print("not anagram")
    