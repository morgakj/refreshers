'''scores=()
print(scores, type(scores))

a= (1)
print(a, type(a))
b= (1,)
print(b, type(b))
c =1,
print(c, type(c))
noise_makers1 = "Dorcas","Bethel","yusuf"
print(noise_makers1, type(noise_makers1))
noise_makers2 =( "Dorcas","Bethel","yusuf")
print(noise_makers2, type(noise_makers2))
#noise_makers1[0]="TK"
print(noise_makers1[0])
#how to update value in a tuple by type casting
noise_makers1 =list(noise_makers1)
noise_makers1[0]="TK"
noise_makers1= tuple(noise_makers1)
print(noise_makers1, type(noise_makers1))
#tuple unpacking
a,b,c =noise_makers1
print(a)
print(b)
print(c)
kingpin,*others =noise_makers1

print(kingpin)
print(others)

*kingpin,others =noise_makers1

print(kingpin)
print(others)
'''
#declaring a tuple
a= ()
print(a,type(a))
b= 1,
print(b,type(b))
c= (1)
print(c, type(b))
names_friends= ("justice"," williams","Hassan","sharp guy","nenwa")
#printing the index of a tuple
print(names_friends,type(names_friends))

print(names_friends[0])
print(names_friends[1])
print(names_friends[2])
print(names_friends[3])
print(names_friends[4])
#type casting tuple in order to update it
names_friends = list(names_friends)
print(names_friends, type(names_friends))
names_friends[0]= "Nanla"
print(names_friends)
names_friends.insert(3, "samuel")
print(names_friends,len(names_friends))
names_friends =tuple(names_friends)
print(names_friends,type(names_friends))
#In Python, tuple unpacking is the process of extracting (or “unpacking”) the values stored in a tuple into separate variables in a single assignment.
a,b,c,d,e,f =names_friends
print(a,type(a))
print(b)
print(c)
print(d)
print(e)
print(f)
*kingpin,others = names_friends
print(kingpin, type(kingpin))
print(others, type(others))
kingpin,*others=names_friends
print(kingpin)
print(others)

