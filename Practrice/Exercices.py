#1.Converting an Integer into Decimals
import decimal

integer = 10
decimalInt = decimal.Decimal(integer); print(decimalInt) #>> 10
print(type(decimalInt)) #>> <class 'decimal.Decimal'>

#2.Converting an String of Integers into Decimals
string = "12345"
decimalStr = decimal.Decimal(string); print(decimalStr) #>> 12345
print(type(decimalStr)) #>> <class 'decimal.Decimal'>

#3.Reversing a String using an Extended Slicing Technique
string = "Python Programming"
print(string[::-1]) #>> gnimmargorP nohtyP

#4.Counting VOWELS in a Given Word
vowels = ["a", "e", "i", "o", "u"]
word = "ProgrammIng"; count = 0
for character in word.lower():
    if character in vowels:
        count += 1
print(count) #>> 3

#5.Counting CONSONANTS in a Given Word
vowels = ["a", "e", "i", "o", "u"]
word = "ProgrammIng"; count = 0
for character in word.lower():
    if character not in vowels:
        count += 1
print(count) #>> 8

#6.Counting the number of occurances of a character in a String
word = "ProgramminG"
character = "g"; count = 0
for ch in word.lower():
    if ch == character:
        count += 1
print(count) #>> 2

#7.Writing FIBONACCI Series
fib = [0, 1]; n=5
#Range stats from 0 by default
for i in range(5):
    fib.append(fib[-1] + fib[-2])
print(fib) #>> [0, 1, 1, 2, 3, 5, 8]
#Converting the list of integers to string
list_to_str = ", ".join(str(e) for e in fib)
print(list_to_str) #>> 0, 1, 1, 2, 3, 5, 8

#8.Finding the Maximum Number in a List
numberList = [12, 3, 55, 23, 6, 78, 33, 4]
max = numberList[0]
for num in numberList:
    if num > max:
        max = num
print("The maximum number in the list",numberList,":",max)
#>> The maximum number in the list [12, 3, 55, 23, 6, 78, 33, 4] : 78

#9.Finding the Minimum Number in a list
numberList = [12, 3, 55, 23, 6, 78, 33, 4]
min = numberList[0]
for num in numberList:
    if num < min:
        min = num
print("The minimum number in the list",numberList,":",min)
#>> The minimum number in the list [12, 3, 55, 23, 6, 78, 33, 4] : 3

#10.Finding the middle Element in a List
numList = [12, 3, 55, 23, 6, 78, 33, 5]
midIndex = int(len(numList)/2)
midElement = numList[midIndex]; print(midElement) #>> 6

#11.Converting a List into a String
list = ["P", "Y", "T", "H", "O", "N"]
list_to_string = "".join(list)
print(list_to_string); #>> PYTHON
print(type(list_to_string)) #>> <class 'str'>

#12.Adding Two ListElements Together
list1 = [1, 2, 3]; list2 = [4, 5, 6]; resList = []
for i in range(len(list1)):
    resList.append(list1[i]+list2[i])
print(resList) #>> [5, 7, 9]

#13.Comparing Two Strings for ANAGRAMS
str1 = "Listen"; str2 = "Silent"
str1 = str1.replace(" ","").lower(); print(str1) #>> listen
str2 = str2.replace(" ","").lower(); print(str2) #>> silent

#Method1: Using sorted()
print(sorted(str1)) #>> ['e', 'i', 'l', 'n', 's', 't']
print(sorted(str2)) #>> ['e', 'i', 'l', 'n', 's', 't']
if sorted(str1) == sorted(str2):
    print("Anagram") #>> Anagram
else:
    print("Not Anagram")

#Method2: Using a dictionary (Manual Count)
if len(str1) != len(str2):
    print("Not Anagram")
else:
    count = {} #Create a ampty dictionary
for ch in str1:
    count[ch] = count.get(ch, 0) + 1 #dict.get(key, default_value=0)
                                     #Returns the value of given key if exists, otherwive returns 0
print(count) #>> {'l': 1, 'i': 1, 's': 1, 't': 1, 'e': 1, 'n': 1}
for ch in str2:
    if ch in count:
        count[ch] -=1
    else:
        print("Not Anagram")
else:
    if all(value == 0 for value in count.values()):
        print("Anagram") #>> Anagram
    else:
        print("Not Aagram")
print(count) #>> {'l': 0, 'i': 0, 's': 0, 't': 0, 'e': 0, 'n': 0}

#Method3: Using collections.Counter
from collections import Counter

print(Counter(str1)) #>> Counter({'l': 1, 'i': 1, 's': 1, 't': 1, 'e': 1, 'n': 1})
print(Counter(str2)) #>> Counter({'s': 1, 'i': 1, 'l': 1, 'e': 1, 'n': 1, 't': 1})
if Counter(str1) == Counter(str2):
    print("Anagram") #>> Anagram
else:
    print("Not Anagram")