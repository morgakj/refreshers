'''contact_list ={
        "yusuf":"08020345678",
        "justice":"08003000000003",
        "morgak":"07043939393939",
        "Bala":"090123345678",
        "Aaron":"0903939393933",
        "Aaron":"012345678920",
        " ":"1234567890",
        2:"1234455"
        }
print(contact_list)
print(contact_list, len(contact_list), type(contact_list))
print(contact_list["Bala"],len(contact_list["Bala"]), type(contact_list["Bala"]))
#print(contact_list["indigo"])
print(contact_list.keys(),type(contact_list))
print(contact_list.values(), type(contact_list))
'''
'''
laptop={
        "Dorcas":[],
        "Ben":[],
        "Dan":[]
        }
laptop["Dorcas"].append("1234")
print(laptop["Dorcas"])
laptop["Ben"].append("qwerty")
print(laptop["Ben"])
laptop["Dan"].append("asdfghjk")
print(laptop["Dan"])
print(laptop , type(laptop))
'''
laptop ={
        "Dorcas":[],
        "Dan":[],
        "Ben":[]
        }
laptop["Dorcas"].append("booKs")
laptop["Dan"].append("1wdrffvgghghghhjjtjtjjtrj")
laptop["Ben"].append("qwertyuiopkkhfx")
print(laptop, type(laptop))









'''Dorcas1=[]
Ben1 =[]
Dan1=[]
laptop1 ={
        "Dorcas1":Dorcas1,
        "Ben1":Ben1,
        "Dan1":Dan1
        }
Dorcas1.append("222222")
print(Dorcas1)
print(laptop1)
Ben1.append("asdfgh")
Dan1.append("123dsdcvfdcfff")
laptop.clear()
print(laptop)
'''
# the three friends sharing the same cart but every person record is there in the main cart
cart1 ={
        "jibrin":{},
        "Bethel":{},
        "Dre":{}
        }
cart1=jibrin=Bethel=Dre=cart1
cart1["jibrin"].update({"biscuit":300})
cart1["Bethel"].update({"maltina":490})
cart1["Dre"].update({"snacks":50000})
cart1["jibrin"].update({"conflakes":30000})
print(cart1)



#the three friends who want to buy gooods in the super market are sharing same shopping cart 
cart=Dan=Dre=Jibrin={}
Dan.update({"milk":30})
print(cart)
Dre.update({"snacks":20})
Jibrin.update({"multina":38})
print(Dan)
