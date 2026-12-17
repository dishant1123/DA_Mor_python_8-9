# list  : mutable   -----> you can change in list . ---->store  multiple data type in list  and its ordered. 

"""
l1 =[1,2,3,4,"daksh",90j,True,89.90]
print(l1)
print(type(l1))
"""
# slicing  : 
"""
every list element is  access by  index number . 
index number always start from 0 .

in slicing  : positive  index number direction  : left to  right 
              negative  index number direction  : right to left
              negative index number always start from -1
"""

"""
l1=[ 1,34,56,78,90,123,456,789,900] 
#   0   1  2  3  4  5   6   7   8 
#    -9 -8 -7 -6 -5 -4  -3  -2  -1
print(l1)
print(l1[0])
print(l1[2 :5])  # 2 index start  5 index end   -----> last index exclude 
print(l1[1:8 :2])  # 1 start index   8 end index  2 step  size  
print(l1[-1])
print(l1[ :7])  # not  given  starting  index then automatically  take 0 index for starting  point . 
print(l1[2 : ])
print(l1[1 : 10 :3 ])
print(l1[ : : 2])
print(l1[ : : -2])
print(l1[ : : -1])
print(l1[-5 :-1])
print(l1[-1 :-9 : -1])
print(l1[-1 : : ])
"""

# built in  function  : sum min max sorted len 

"""
l1=[ 1,-34,56,78,90,123,456,789,900] 
print(len(l1))
print(min(l1))
print(max(l1))
print(sorted(l1))  # by defult  sorted function  return  list : asc to desc 
print(sum(l1))
"""

# method  : 

# append : add element  at last  position
# l1=[ 1,-34,56,78,90,123,456,789,900] 
 
"""l1.append(200)
print(l1) 
"""
# clear copy 
"""
l1.clear()
print(l1)

l2 =l1.copy() 
print("l1" ,l1)
print("l2" ,l2)"""

# index : 
"""
print(l1.index(456))
"""

# insert pop remove  : 
"""l1.insert(2,"mahir")
print(l1)

l1.pop() # if  you not  given  any arg in pop then  its remove the last  element .  
l1.pop(2)  # if given arg then its  remove  by  index number. 
print(l1) 

l1.remove(900)
print(l1)
"""
# hw  what is difference between  remove and pop  method . 

# count 
"""
print(l1.count(900))
"""
# reverse :
"""
l1.reverse()
print(l1)
"""
# extend : two list  merge 
"""
l2=['banana','apple','mango','kiwi']

l1.extend(l2)
print(l1)
"""

# extra  que  : 

# task  :1 seprate the  odd and even element in list  and store  them in different list like  odd list element  and  even list element  . 

"""
odd =[] 
even=[]
l1 =[1,2,56,78,90,169,90]

for i in l1 : 
    if i % 2==0 :  #
        even.append(i)
    else :
        odd.append(i)
print("odd list" ,odd)
print("even list" ,even) 
"""
# task :2 ask user to enter the  5 number store in to the  list  and then seprate the odd and even list . 

n=int(input("enter the number : "))
l1=[]
for i in range(1,n+1):
    element =int(input("enter the element : "))
    l1.append(element)
print(l1)

odd =[]
even=[]
for j in  l1 :
    if j % 2==0 :
        even.append(j)
    else :
        odd.append(j)
print("odd list" ,odd)
print("even list" ,even)

# hW : solve que  : 1 3 5 7 8 9 