a = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
del a[-1]
print(a) #>> [0, 1, 2, 3, 4, 5, 6, 7, 8]

a = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
del a[2:4]
print(a) #>> [0, 1, 4, 5, 6, 7, 8, 9]

fruits = ["apple", "banana"]
fruits.append("orange")
print(fruits) #>> ['apple', 'banana', 'orange']

fruits = ["apple", "banana"]
more_fruits = ["orange", "mango"]
fruits.extend(more_fruits)
print(fruits) #>> ['apple', 'banana', 'orange', 'mango']

numbers = [1, 2]
numbers.extend((3, 4))
print(numbers) #>> [1, 2, 3, 4]

letters = ["a", "b"]
letters.extend("cd")
print(letters) #> ['a', 'b', 'c', 'd']

numbers = [10, 20, 30, 40]
numbers.insert(2, 25)
print(numbers) #>> [10, 20, 25, 30, 40]

numbers = [10, 20, 30, 20, 40]
numbers.remove(20)
print(numbers) #>> [10, 30, 20, 40]

colors = ["red", "green", "blue"]
removed = colors.pop()
print(colors) #>> ['red', 'green']
print("removed:", removed) #>> removed: blue

scores = [100, 90, 80]
removed = scores.pop(1)
print(scores) #>> [100, 80]
print("removed:", removed) #>> removed: 90

fruits = ["apple", "banana", "orange"]
fruits.clear()
print(fruits) #>> []

numbers = [10, 20, 30, 20, 40]
pos = numbers.index(20, 2)
print(pos) #>> 3