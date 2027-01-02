# string  : immutable collection of characters. 

"""
s1="my name is pradeep shah."
s1="2345678"
print(s1)
print(type(s1))
"""

# built in function  : len min max  sorted sum 
"""
s1="my name is pradeep shah."
 
print(len(s1))
print(min(s1))
print(max(s1))
print(sorted(s1))
"""

# slicing : [start : stop : step]
"""s1="my name is pradeep shah."

print(s1[0])
print(s1[2])
print(s1[2:6])
print(s1[-1]) 
print(s1[1 : 10 :2])
print(s1[-2 :-5])#
print(s1[: : -1])        # reverse string 
"""
# concate the  string  use + operator  : 

s1="jeet"
s2="shah"
print(s1+s2)

# tasks  : use  slicing  only  . 
"""
1. take  your full name as input . 
input : dishant  dipakkumar shah 
output : d.d.shah 

2. ask user to enter the  tow string swap the first three character to second  string and  vice versa. 

input a : color 
input b : full 

output a :fulor 
output b :coll  

""" 
a=input("enter first string : ")  # color 
b=input("enter second string : ")  # full  

first_string= b[0 :3]+a[3 :]
second_string= a[0 :3]+b[3 :]
print("first_string : ",first_string)
print("second_string :",second_string)
