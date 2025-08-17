'''# Given this list:
fruits = ["apple", "banana", "mango", "orange"]
fruit.append("grapes")
fruits.insert(2, "cherry")
fruits.pop("banana")
fruits["orage"]="watermelon"
new=["pear", "kiwi"]
fruits.extend(new)
print(fruits)
 1. Add "grape" to the end of the list.
 2. Insert "cherry" at index 2.
 3. Remove "banana" from the list.
4. Replace "orange" with "watermelon".
 5. Extend the list with ["pear", "kiwi"].

# Given this list:
data = [10, 20, 30, 40, 50]

1. Append 60 to the list.
2. Insert 15 at index 1.
3. Remove the first element from the list.
 4. Change the value at index 3 to 45.
5. Add [70, 80] as separate elements to the list.

# Given this tuple:
colors = ("red", "blue", "green", "yellow")

1. Convert the tuple to a list.
2. Add "purple" to the end.
3. Replace "blue" with "black".
4. Convert it back to a tuple.
# Given this tuple:
numbers = (1, 2, 3, 4, 5)

1. Concatenate it with another tuple (6, 7, 8).
2. Slice the first four elements from the new tuple.
3. Convert the tuple to a list and remove the value 3.
4. Convert it back to a tuple.
5.
'''
# question 1
fruits = ["apple", "banana", "mango", "orange"]
fruits.append("grapes")
fruits.insert(2, "cherry")
print(fruits)
fruits.remove("banana")
print(fruits)
fruits[3]="watermelon"
new_fruits=["pear", "kiwi"]
fruits.extend(new_fruits)
print(fruits)
#quetion2
data = [10, 20, 30, 40, 50]
data.append(60)
print(data)
data.insert(1, 15)
print(data)
data.remove(10)
print(data)
data.insert(3,45)
print(data)
data.insert(1,70)
print(data)
data.insert(3,80)
print(data)
#question3
''' Given this tuple:
colors = ("red", "blue", "green", "yellow")

1. Convert the tuple to a list.
2. Add "purple" to the end.
3. Replace "blue" with "black".
4. Convert it back to a tuple.
'''
colors = ("red", "blue", "green", "yellow")
colors = list(colors)
colors.append("purple")
print(colors)
print(colors)
colors[1]= "black"
print(colors)
colors= tuple(colors)
print(colors)
colors= list(colors)
colors[0],colors[-1] = colors[-1],colors[0]
print(colors)
#question 4


'''
1. Concatenate it with another tuple (6, 7, 8).
2. Slice the first four elements from the new tuple.
3. Convert the tuple to a list and remove the value 3.
4. Convert it back to a tupl
mbers = (1, 2, 3, 4, 5)
'''
numbers = (1, 2, 3, 4, 5)
numbers +=(6,7,8)
print(numbers)
print(numbers[:4])
numbers= list(numbers)
numbers.remove(3)
print(numbers)
numbers =tuple(numbers)
print(numbers)


