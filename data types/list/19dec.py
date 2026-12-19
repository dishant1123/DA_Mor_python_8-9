"""
1 3 5 7 8 9
task : 3 take list from user append all element in list and remove duplicate element in the list.
         input : [1,2,3,4,4,5,5,6,7,8,9,9,10]
         output : [1,2,3,4,5,6,7,8,9,10]   

"""
"""list_of_elements=[]
l1=[1,2,3,4,4,5,5,6,7,8,9,9,10]

for i in l1 :
    if i not in list_of_elements:
        list_of_elements.append(i)
print(list_of_elements)
"""

"""
task  : 5 take list from user append all element in list and print pelindrome num in list 
 
         input : [121 , 131 , 123 ,145 , 789 ]
         output :  [121,131]
"""
"""
logic : 

num =123 
rev=321 
1. r= num % 10  -------> r = 0 % 10  =1  
2. rev = rev * 10 +r  ----->rev = 32 * 10 +2 =321 
3. num = num //10     -----> num = 1 // 10  =0   
"""

"""l1= [121 , 131 , 123 ,145 , 789,4545,6767,149,141 ]
peli_num =[] 

for i in l1:   # 121
    temp =i     #   temp =121 
    rev =0      # rev =1 
    while temp > 0 :   # while 0 > 0  :
        r = temp % 10       #r =1 % 10 =1  
        rev =rev *10 +r    # rev  = 121   
        temp = temp // 10  # temp = 1 //10 =0  
    if i == rev :  # 121 == 121
        peli_num.append(i)
print(peli_num)

"""
"""
task : 7 Write a Python program to get the second largest number from a list.
	input  : [1,2,3,4,10,9,6,7]
	output : 9

"""

"""
l1 =[1,2,3,4,10,9,6,7,999]
sorted_l1 = sorted(l1)  # 1 2 3 4 5 6 7 8 9 10
print("secondlargest element is :",sorted_l1[-2])
"""
"""
task : 8 Write a Python program to get the second smallest number from a list.
	input  : [1,2,3,4,10,9,6,7]
	output : 9
"""

"""
task  : 5 take list from user append all element in list and print reverse num in list 
 
         input : [121 , 131 , 123 ,145 , 789 ]
         output :  [121,131,321,541,987]
"""