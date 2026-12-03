# loop  : iteration ------> repeatation 
"""
2 type  loop  : 

1. for  loop   : 
    syntax : 
    
    for  (variable name)  in  range(start,stop,step):
        print(variable name)

2. while  loop  
""" 

# ex :1 print  1 -100. 
"""
for i in range(1,100):  # for 101
    print(i,end=" ")        #  1 2  3  99 100
"""

# ex :2 print  20 -90 
"""
for  j in range(20,91):
    print(j,end=" ")
"""

#ex :3 print  100 -1
"""
for  k in range(100 ,0,-1):
    print(k,end=" ")


for  k in range(100 ,0,-2):  # 100 ,98   .....2 
    print(k,end=" ")
"""

# ex :4 print  the  odd number  from 1 -100 
"""
for k  in range(1,101,2):
    print(k,end=" ")
"""

# ex :5 print  the  number  like  -10  to  +10   ----->-10 -9 -8 -7 .... 0 1 2 3  ...9 

"""
for k  in range(-10,10):  # 10 -10 
    print(k,end=" ")
"""

# ex :5 
"""
for k  in range(1,101,3):  # 1 4 7 10 ....100
    print(k,end=" ")
"""

#ask user to enter the number  and  print  between two  range . 

"""start =int(input("enter the start number : "))
end = int(input("enter the end number : "))

for  j in range(start,end+1):
    print(j,end=" ")
    
"""

# not  give starting  point  then by default  start with 0. 
"""
for  i in range(100):  # 100,3
    print(i,end=" ")
"""

# ask user to  enter the number and print the  even number till the  range . 

"""
num =int(input("enter the number : "))

for i in range(1,num+1):    #    
    if i % 2==0 :     #   3 % 2==0 
        print(i,end=" ")   # 2 
"""

# ask user to  enter the number and print the  odd number till the  range . 
"""num =int(input("enter the number : "))

for i in range(1,num+1):    #    
    if i % 2==1 :     #   3 % 2==0 
        print(i,end=" ")   # 2 
"""

"""
HW : 

1. ask  user  to enter the  two range  and  print the  number  between  two  range .
2. ask user to enter the  number  and  print  like  : 100 , 99 ,98 ,97 .....1 
3. print  -30 to +50   (not  using use input)

4. print the sum  of all even number between  1-20. 
 hint  : 2 +4 +6 +8 ...20 =  
 use  the  sum variable declare with  0  before using  for  loop  and  then  addition apply in for  loop .


"""
