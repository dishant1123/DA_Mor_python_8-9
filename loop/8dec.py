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

# ans 1 
"""
num =int(input("enter the number : "))  # 5 
f =1 

for i in range(1,num+1):  #5 , 6  
        f =f  * i        #  f =120  
print("factorial of  number is  : ",f)   # 120 ----> 5! ---->1*2*3*4*5 =120
"""
# ans :2  22 

"""
num =int(input("enter the number : "))  # 22
sum =0   # sum =0 
mul=1    # mul = 1 

for i in range(0,(len(str(num)))) : #  1, 2
    r= num % 10    #  r =  2  % 10 =2
    sum =sum +r    # sum =4
    mul = mul * r   # mul=4
    num = num //10     # num =0 

if sum == mul :   # 4 ==4  
    print("twin number")
else :
    print("not a twin number")
"""

"""
num =int(input("enter the number : "))  # 5 
print(num)
print(len(str(num)))   # 123  ----> int -----> string  ----> "123" ---->3
"""

"""name =input("enter the  name  : ")  # "123456789"
print(name)
print(len(name))
"""

# armstrong number  : 
"""
 -----> digit  : 153  -----> 3 digit 
 
 power  : 1**3   5**3    3**3   ---->1  125 27  
 sum = 1+125+27 =153
 
 1634  ----> 4 digit 
 
 power  = 1**4   6**4    3**4    4**4  --->1 1296  81  256 
 sum = 1+1296+81+256 =1634
"""


