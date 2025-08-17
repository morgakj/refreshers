'''
noise_makers =[]
  
print(noise_makers,len(noise_makers))
noise_makers.append("Dorcas")
print(noise_makers, len(noise_makers))
noise_makers.append("Bethel")
print(noise_makers, len(noise_makers))
colors = ["blue","black", "green", "yellow","red", "white"]
print(colors, len(colors))
# remove the last item using pop method
colors.pop()
print(colors,len(colors))
colors.remove("black")
print(colors, len(colors))
colors.append("orange")
print(colors,len(colors))
# how to inser element
colors.insert(1, "gray")
print(colors,len(colors))
#trying to element that does not exist in the list
#colors.remove("voilet")
colors.insert(10, "voilet")
print(colors, len(colors))
fruits = [ "orange", "mango", "apple", "pear"]

print(fruits[0])
print(fruits[-1])
fruits[1]= "grapes"
print(fruits)
#swaping the positions in the list
#fruits[0],fruits[-1]=fruits[-1],fruits[0]
fruits[0],fruits[-1] = "pear", "oranges"
print(fruits)
print(fruits[0:3])
fruits=fruits[0:3]
print(fruits)
'''
a =[1,2,3,[4,5,[6,7,[8],9]]]
a[3][2][2]
print(a)
a[3][2][3]
print(a)
print(a,len(a))
'''
yusuf= ["yusuf", False, 9]
print(yusuf[2])
yusuf[2] +=5
print(yusuf)
'''
y=[1,2,["yusuf",False,"9"]]
print(y[2][2],type(y[2][2]))
y[2][2]=int(y[2][2])
print(y[2], type(y[2]))
print(y[2][2],type(y[2][2]))
y[2][2]= int(y[2][2])+5
print(y)
y[2][2]=str(y[2][2])
print(y[2][2], type(y[2][2]))
# the list of cars
list_cars =["Honda","Toyota","Nissan","Volvo"]
print(list_cars, type(list_cars))
list_cars.append("Opel")
print(list_cars)
list_cars.append("Hilux")
print(list_cars)
list_cars.append("Tundra")
print(list_cars)
list_cars.append("Lexus")
list_cars.append("Ford")
print(list_cars,len(list_cars))
#using insert method
list_cars.insert(3, "BMW")
print(list_cars)
# using pop method
list_cars.pop()
print(list_cars)
list_cars.remove("Opel")
print(list_cars)
# swapping the position of list items or element
list_cars[0],list_cars[-1] = list_cars[-1],list_cars[0]
print(list_cars)
list_cars[1], list_cars[-2] = list_cars[-2], list_cars[1]
print(list_cars)
list_cars[2], list_cars[-3] = list_cars[-3],list_cars[2]
print(list_cars)
print(list_cars[0])
print(list_cars[-1], type(list_cars[-1]))
