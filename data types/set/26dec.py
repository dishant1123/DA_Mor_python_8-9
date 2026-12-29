"""
list : mutable  ----> you changes in  list  ----> ordered  
tuple : immutable  ----> you can't changes in tuple  ----> ordered 
dict : mutable  ----> you changes in dict  ----> unordered ----> key  value  pair 

"""

# set : mutable  ----> you changes in set  ----> unordered ----> no duplicate values 

"""
s1={100,2,3,4,5,6,"pradeep",90j,True,"pradeep",78}
print(s1)
print(type(s1))
"""
# note : set is  unorderd so you can't access the elements by index and  no slicing  possible in set. 

# empty set : 

"""s2=set()
print(s2)
print(type(s2))
"""

# built in function  : 

"""
s1={10,2,3,4,5,6,False,78,True,101,10}
print(len(s1))
print(max(s1))
print(min(s1))
print(sum(s1))
print(sorted(s1))
"""

# methods : 

# s1={10,2,3,4,5,6,False,78,True,101,10}

# s1.add(100)
# s1.add(101)

# print(s1)

# s2 =s1.copy()  # new memory allocation  ----> copy()
# s2.add(123)
# print("s1",s1)
# print("s2",s2)

# s2 =s1  #  memory share  ----> view ()
# s2.add(123)
# print("s1",s1)
# print("s2",s2)

# s1.discard(104)# if you give arg  but not  in set then  discard  method give  same  set. 
# print(s1)

# s1.remove(2)  # if you give arg  but not  in set then  remove  method give  KEY ERROR. 
# print(s1)


# union , intersect , difference : 

"""
s1={1,2,3,4}
s2={2,4,6}
s3={1,2,3,4,5,6,7,8,9}
"""
"""
print(s1.union(s2))  # union  method  give  all  elements  from  both  sets.
print(s1.intersection(s2))  # intersection  method  give  common  elements  from  both  sets.
print(s1.difference(s2))  # difference  method  give  elements  from  1st  set  which  not  in  2nd  set.
print(s2.difference(s1))
"""

# print(s1.symmetric_difference(s2))  # symmetric_difference  method  give  all  elements  from  both  sets  except  common  elements.

# difference , difference_update : 

"""print(s1.difference(s2))  # s1-s2 
print("before  update  : ",s1)
s1.difference_update(s2)
print("after  update  :",s1)

"""

# intersection , intersection_update : 

"""print(s1.intersection(s2))  # s1 common  element s2
print("before  update  : ",s1)
s1.intersection_update(s2)
print("after  update  :",s1)
"""

# super set , subset , disjoint : 
"""s1={1,2,3,4} 
s2= {5} 
s3={1,2,3,4,5,6,7}
"""
# print(s3.issuperset(s1))  # method  start is   ----> your output will be  boolean value. 
# print(s2.issubset(s1))
# print(s1.isdisjoint(s2))

# update , pop : 

"""s1={100,2,3,4,90}
s2={45,67}

s1.update(s2)
print(s1) 

print(s1.pop() ) # pop  method  remove  any  random  element  from  set.
print(s1) 
"""
# frozenset :  immutable collection of  elements. -----> unordered. 

"""fsz=frozenset([10,2,3,4,5,90])
fsz=frozenset({10,2,3,4,5,90})
fsz=frozenset((10,2,3,4,5,900))
print(fsz)
print(type(fsz))
"""
# method  : 


