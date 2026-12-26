#data types
name="calal" # string - str
age=20 #integer - int
weight=65.55 #float 
complex=2j 
print("ad:",name,"yas:",age,"ceki:",weight,complex)
print("ad:"+name + "yas:"+ str(age)+ "ceki:"+str(weight)+ "qarisiq:"+str(complex))
print(type(name))
print(type(age))
print(type(weight))
print(type(complex))
mylist=["red","blue","yellow","green"] #list
myTuple=("banana","cherry","apple","grape") #tuple- deyismeyen list
print(type(mylist))
print(mylist)
print(type(myTuple))
print(myTuple)
myrange=range(10) #data type - 0 dan baslayaraq 10 a qeder(10 daxil deyil)ededler siyahisi verir.
print(type(myrange))
print(myrange)
print(*myrange)
mydict={"name:", "calal","age",34} #data type
print(type(mydict))
print(mydict)
"""
data types
"""
myset={"banana","cherry","apple","grape"}
myfrozenset=frozenset({"banana","cherry","apple","grape"})
print(myset)
print(myfrozenset)