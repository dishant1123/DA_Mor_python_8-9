# tuple  : immutable   -----> you can't changes in tuple. -----> ordered 

"""t1=(1,2,3,4,5,6,7,8,9,10,"pradeep","Dhruv",True,90j)
print(t1)
print(type(t1))

t2 = 23,45,89,"mahir","alpa" 
print(t2)
print(type(t2))

t3 = 1 ,
print(t3)
print(type(t3))
"""

# slicing  : 
"""
t1=(10,2,13,4,15,6,7,8,-9,100)
print(t1[0])
print(t1[2:5])
print(t1[-5])
print(t1[2 :5 :2])
print(t1[ : : -1])
"""
# built in function  : len min max  sorted sum 

"""
t1=(10,2,13,4,15,6,7,8,-9,100)
print(len(t1))
print(min(t1))
print(max(t1))
print(sum(t1))
print(sorted(t1))  # asc to desc
print(sorted(t1,reverse=True))  # desc to asc
"""

# methods : 

"""
t1=(10,2,13,4,15,6,7,8,-9,100)

print(t1.count(10))
print(t1.index(-9))
"""

# task : 1 
"""
input : (10,2,13,4,15,6,7,8,-9,100) 
output : (10,2,13,4,15,6,7,8,-9,100,"daksh") 
"""
"""
t1 = (10,2,13,4,15,6,7,8,-9,100) 

print(t1)
l1 =list(t1)
l1.append("daksh")
result =tuple(l1)
print("final  output :",result)
"""

# tuple list  : 

"""
t1=([1,2,3],
    [4,5,6],
    [7,8,9])
print(t1)
print(t1[0])
print(t1[2][2])
"""

# 1. What will be the output of the following code?
"""tup = (10, 20, 30, 40)
tup[2] = 50
print(tup)
"""
# d   m    j   z   a   g   d   p  
# a.(10,20,50,40)  d j a  
# b.(10,20,50,30,40) g 
# c.error  m z 
# d.none  d p


# 11. 

"""
t1 =(1,[2,3],7,8,9)
t1[1].append(5)
print(t1)
"""
"""
a.error   a g d z 
b.(1,[5,2,3],7,8,9) j  d
c.(1,[2,3],5,7,8,9) p 
d. none   if  you select the d then why ??  ----> m
"""


# 12 : 

"""tup =(1,2,(3,4,(5,6)))
#     0 1  2 
print(tup[2][2][1])
"""
"""
a.1 
b.2 
c.6 
d.5

"""
# break  
"""
for i in range(5):
    if i==3:
        break
    print(i)
"""

# contunie :  iteration  skip  and loop contunie
"""
for i in range(10):
    if i==3:
        continue
    print(i)
"""
# pass 
for i in range(10):
    if i==3:
        pass
    print(i)



