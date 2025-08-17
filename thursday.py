list_1 =["Banana","orange","Guava", "Pear","cherry"]
prices=[100,400,500,1000,7000]
items_price = {
        list_1[0]:prices[0],
        list_1[1]:prices[1],
        list_1[2]:prices[2],
        list_1[3]:prices[3],
        list_1[4]:prices[4]
        }
print(items_price, type(items_price))
print(items_price.keys(),items_price.values())
if "biscuit" in items_price:
    print("Banana is a sweet fruit")
else:
    print("you miss out")
items_price.update({"sugar cane":2300})
items_price["Banana"] =40000
print(items_price)
# how to manipulates list and and tuples
num1 =(1,2,3,4,5,)
num2=(6,7,8,9,10)
num1+=num2
print(num1)
num1=list(num1)
num1[0],num1[9]= num1[9],num1[0]
print(num1, type(num1))
num1= tuple(num1)
print(num1)
num ="2"
num3 = "2"
num4 = num + num3
print(num4)
score = float(input("please enter your score\n"))
if score >=70 and score <=100:
    result = "A"
elif score >=60 and score<=69.9:
    result ="B"
elif score >=50 and score <=59.9:
    result ="C"
elif score >=45 and score <=50.9:
    result ="D"
if score < 45:
    result ="F"
elif score >100:
    result= "out of range"
print(result)
grade =[("panshak", "A"),("justice","C"),("Godiya","A"),("Aaron","B")]
grades = {
        grade[0][0]:grade[0][1],
        grade[1][0]:grade[1][1],
        grade[2][0]:grade[2][1],
        grade[3][0]:grade[3][1]
        }
print(grades)
