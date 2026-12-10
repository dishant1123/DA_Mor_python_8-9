# amg  number  : 
"""num =int(input("enter the number : "))  # 1634 
sum =0 
digits = len(str(num))   # -----> 4 
temp =num    # tem p=1634 
for i in range(digits) :   #  3 ,4 
    r= temp %10              #  r =1 % 10 =1 
    power =pow(r,digits)   # power =1 
    sum =sum +power       # sum =1634 
    temp =temp //10    # temp = 1 //10 =0 
    
if sum == num :  #1634 ==1634
    print("amg number")
else :
    print("not amg number")
"""

# while  loop  : 
"""
syntax : 

i= intialization ---->start 
while condition :    ------> ending 
    print()
    inc/dec  ----> 

"""

# 1-100 using  while  loop  

"""
x=1    # 101    
while x <=100 :  # 101 <= 100
    print(x,end=" ")  # 1 2 3  ...100
    x=x+1    # x =101
    
print("x value  end of the  loop is  : \n",x)
"""
# a. 100  b.101   c.99  d.nai khber 

# even  print  ------> 30 -90 
"""
x=30    #    
while x <=90 :  # 
    print(x,end=" ")  # 
    x= x+2   # 
"""

# odd number  :  -20 to +20 
"""
x=-20   #    
while x <=20 :  #  -20 <= 20 
    if x % 2==1 :   #  if  -20 % 2 ==1
        print(x,end=" ")    # 
    x= x+1   #  
"""

# 40 to -40  even  : 

"""x=40   #    
while x >=-40 :  #  -20 <= 20 
    print(x,end=" ")    #
    x= x-2   #  
"""

# prime  perfect  amg   sum factorial   twin  : 

# factorial :  

"""
num =int(input("enter the number : \n"))  # 5 
fact =1    # fact =1 

while num > 0 :  #0  > 0  
    fact = fact *num   # fact =120
    num = num-1         # num = 0
print("factorial  of the  number is : \n",fact) 
"""

# twin  : 
"""num =int(input("enter the number : \n"))  # 123
sum =0 
mul=1 

while num > 0 :  # 0  > 0
    r= num %10   # r = 1
    sum =sum +r   # sum = 6
    mul = mul *r  # mul = 6
    num = num//10  # num = 0

if sum == mul : 
    print("twin  : \n")
else :
    print("not  twin  : \n")
"""

