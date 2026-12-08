"""
4. print the sum  of all even number between  1-20. 
 hint  : 2 +4 +6 +8 ...20 =  
 use  the  sum variable declare with  0  before using  for  loop  and  then  addition apply in for  loop .
"""

"""n=int(input("enter the  number  : "))  # 5 
sum =0  

for i in range(1,n+1):  # 5,6 
    if i % 2==0 :  # 5 %2 ==0 
        sum =sum +i        # sum =6
print("sum of  all  number  is  : ",sum)   # 0 2 2 6 6
"""

# prime number  : 
"""
only  2 factors  :  

4 factors  : 1,2,4 ---->3  ---- not  prime 
9 factros  : 1,3, 9  ---> not 
7 factors  : 1,7 ----> prime 
33 factors : 1,11,3,33 ----> not 
31 factors : 1,31 ----> prime

"""

"""
n=int(input("enter the  number  : "))  # 4
# p=0   # p=0 

for i in range(1, n+1) :  #7, 8 
    if  n % i ==0 :       # 7 % 7 =0
        p = p +1   #      p = 3
         
if p ==2 : #3 ==2
    print("prime")
else:
    print("not prime")
"""

# perfect number  : 
"""
6 factors : 1,2,3,6 
factors of  sum  : 1+2+3 = 6  ----> perfect number

28 factors : 1 2 4 7 14 28 
             1+2+4+7+14 ----> perfect number  

100 factors  : ----> not  perfect number  
             
"""

n=int(input("enter the  number  : "))  #6
sum =0
for i in range(1, n) :  #5,6
    if  n % i ==0 :       # 6 % 5 ==0 
        sum =sum + i    # sum =6
        
if sum == n : #6==6
    print("perfect number")
else:
    print("not perfect number")
    
"""
task  :1 ask user to enter the  number and  print  factorial of  that  number. 
      input  : 5
      output : 120    -----> 1*2*3*4*5 --->120 

task : 2 ask user to enter the  number and check its  twin or  not . 
        input  : 123 
        output : twin number 
            condition  : each digit  sum  : 1+2+3 =6 
                         each  digit  multiply : 1*2*3 =6 
            if  sum ==mul :
                print("twin number")
"""

