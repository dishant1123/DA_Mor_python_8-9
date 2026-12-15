"""
python  : high level programming language   ----> open source --->free  

use  : 
1. AI ML  
2. web development 
3. gaming  
4. hacking  
5. data science  : data cleaning  processing  analysis  visualization
6. GUI : graphical user interface
ex : you tube , spotify , PUBG 

developer : guido van rossum ---> 1991   ----> python 1.0
"""
# print("hello world")
'''print('dhruv')
print("dishant")
print("shah")
'''
# comment  : 
"""
1. single line comment : #  -----> ctrl + / 
2. multi line comment  : """ """  or ''' '''
"""

# escape sequence character:
"""
1. \n  : new line
2. \t : tab space
3. \b : back space
4. end = remove the white space 

"""
# zuber khan
"""
print("zuber",end="\b\b")  
print("khan")

"""

# data type  : 
"""
1. int : store  positive and negative integer value 
2. float : store decimal number
3. bool : true or false
4. string/char : a to z , special character , 0 to 9
5. complex number  : 2 part  : 1. immiginary  2.real part  
        ex : 34 + 90j 
"""

"""a=90567   # a varible name  90 value  ----> static value 
print(a)
print("a value is  : ",a)
print(type(a))

b=78.0
print(b)
print("b value is  : ",b)
print(type(b))

c="ramesh"
print(c)
print("c value is  : ",c)
print(type(c))

d=True
print(d)
print("d value is  : ",d)
print(type(d))

e=78+90j 
f=78 +67j
print(e)
print("e value is  : ",e)
print(type(e))

print(e+f)
"""

# use input  : 

"""
a=int(input("enter the value of a : "))
b=int(input("enter the value of b :"))

print("a value is  : ",a)
print("b value is  : ",b)
print("a+b value is  : ",a+b)
"""
# note : int  value not store float. 

# float :
"""a=float(input("enter the value of a : "))
b=float(input("enter the value of b :"))

print("a value is  : ",a)
print("b value is  : ",b)
print("a+b value is  : ",a+b)
"""
# note : float store the  int  value . 

# string  : 

"""name =str(input("enter the name :")) 
sur_name=input("enter the sur name : ")
print("name is  : ", name)
print("sur name is  : ",sur_name)
print("full name is  : ",name+sur_name)
print("full name is  : ",name+ " "+sur_name)
"""

# task  : 1 
"""
ask user to enter the number and  concate them. (int type)
input  a : 90 
input  b : 78
output : 9078
"""

"""
a=int(input("enter the value of a : "))
b=int(input("enter the value of b :"))

print(a,end="")
print(b)
""" 
"""a=int(input("enter the value of a : "))
b=int(input("enter the value of b :"))

if a>b :
        print("a is  big")
if b>a :
        print("b is  big")
else :
        print("a and b are equal")
"""

x = 1
if x:
    print("Yes")
else:
    print("No")