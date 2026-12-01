"""
task  :1 
ask user to enter the character  and check whether the character is a vowel or consonant or special character or digit.

input  : %
output  : special character
"""
"""
ch =input("Enter a character: ")  # 7

if ch =='a' or ch =='e' or ch =='i' or ch =='o' or ch =='u':
    print("vowel")

elif ch >'a'  and ch <='z' :   # 118 > 97 and  118 <=122
    print("consonant")

elif ch >='0'  and ch <='9' :   # 7 > 0  7 < 9 
    print("digit")
    
else : 
    print("special character")
"""

# task  :2 
"""
ask user to enter the salary and  calculate the  HRA and DA based on basic salary  . 
apply this  formula to calculate the basic salary  : 

    basic salary  = salary  +HRA  +DA  
    
Salary      HRA    DA 
<=10000     10%    5%    ------> 0 -10000 
<=20000     20%    15%
>20000      30%    25%


input  : 5000    ------> hra = salary  * 0.10  = 5000 * 0.10 = 500 
                         da = salary  * 0.05 = 5000 * 0.05 = 250
                         basic_salary  = salary +hra +da -----> 5000+500 +250 = 5750  
"""

salary = int(input("Enter the salary: "))  

if salary  <=10000 : 
    hra = salary  * 0.10 
    da = salary  * 0.05 
    basic_salary  = salary +hra +da 
    print("basic salary is : ",basic_salary)
    
elif  salary <=20000 : 
    hra = salary  * 0.20 
    da = salary  * 0.15 
    basic_salary  = salary +hra +da 
    print("basic salary is : ",basic_salary) 
else : 
    hra = salary  * 0.30 
    da = salary  * 0.25 
    basic_salary  = salary +hra +da 
    print("basic salary is : ",basic_salary)