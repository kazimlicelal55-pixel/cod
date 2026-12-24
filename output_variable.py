#output variable
text="I am learning Python"
print(text)   #function
# use + and ,
x="I "
b="am "
c="student "
print(x,b,c)
print(x + b + c)
z=7
a=5
print(z+a)
# Global variables
text= "python"
def myfunction():
    global text
    text="great" #local variable
    print(text)
myfunction()
print(text)