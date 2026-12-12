# nested  loop : 
"""
syntax  : 
for i in range () : 
    for j in range() 

"""

# ask user to enter two range  start and  ending and  print prime  number between  two range . 
"""
input  a = 10 
input  b = 50 

output  : 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
"""

"""
start =int(input("enter the  starting range  : ")) # 20 
end =int(input("enter the  ending range  :"))    # 100 

for i in range(start ,end+1) :     #   21 , 101 
    count =0                        # count =0 
    for j in range(1, i+1) :   # 1 22 
        if i % j ==0 :       # if   20 % 20 == 0  
            count =count+1        # count =6
    if count ==2:  # 6==2     
        print(i,end =" ") #23
"""

# ask user to enter two range  start and  ending and  print amg  number between  two range . 

"""start =int(input("enter the  starting range  : ")) #  
end =int(input("enter the  ending range  :"))    # 

while start <=end :  # 154  <= 10000
    digits = len(str(start)) #  digits = 3 
    sum =0      # sum =0 
    temp =start   # temp = 154   # start =154  
    while temp >0 :  # 0 > 0 
        r =temp %10    # r = 1 %10 = 1 
        sum = sum + pow(r,digits)    # sum = 153
        temp = temp //10    # temp =1 //10 =0
    if sum == start :   # 153 == 153
        print(start,end =" ")  # 153 
    start = start +1
"""

# perfect in range  ,  twin  number  in range   

# pattern  : 

""" 
1.          2.           3.           4.            5.            6. 
*           * * * * *    1            5 4 3 2 1     1             * * * * * 
* *         * * * *      1 2          5 4 3 2       1 4           * * * * * 
* * *       * * *        1 2 3        5 4 3         1 4 9         * * * * * 
* * * *     * *          1 2 3 4      5 4           1 4 9 16      * * * * * 
* * * * *   *            1 2 3 4 5    5             1 4 9 16 25   * * * * *

"""

# 6 : 
"""
for i  in range (1,6):  # 2, 6 
    for j in range(1,6):  # 5,6 
        print('*',end=" ")  # * 
    print()
"""
# 1 : 
"""
for i  in range (1,6):  # 2, 6 
    for j in range(1,i+1):  # 5,6 
        print('*',end=" ")  # * 
    print()
"""

# 2 : 

"""
for i  in range (5,0,-1):  # 2, 6 
    for j in range(1,i+1):  # 5,6 
        print('*',end=" ")  # * 
    print()

"""
# 3 : 
"""
for i  in range (1,6):  # 2, 6 
    for j in range(1,i+1):  # 5,6 
        print(j,end=" ")  # * 
    print()
"""
# 4 
"""for i  in range (5,0,-1):  # 2, 6 
    for j in range(1,i+1):  # 5,6 
        print(j,end=" ")  # * 
    print()
"""

# hw  : 4,5 

"""
7.           8.           9.         10.           12 . 
* * * * *    * * * * *           *          *           * 
  * * * *     * * * *          * *         * *         * * 
    * * *      * * *         * * *        * * *       * * * 
      * *       * *        * * * *       * * * *     * * * *
        *        *       * * * * *      * * * * *   * * * * * 
                                                     * * * *  
                                                      * * * 
                                                       * * 
                                                        *
                                                       
"""

# 7 
"""
for i  in range (1,6):  # 3, 6  
    for k in range(1,i) :  # 1,3
        print(' ',end=" ")
    for j in range(5,i-1,-1): # 5 ,2  
        print('*',end=" ")  # * * * * * 
    print()                 #   * * * * 
                            #     * * * 
""" 
# 8 :
"""
for i  in range (1,6):  # 3, 6  
    for k in range(1,i) :  # 1,3
        print(' ',end="")
    for j in range(5,i-1,-1): # 5 ,2  
        print('*',end=" ")  
    print()                 
"""                            
# 9 : 

"""
for i  in range (1,6):  # 2, 6 
    for k in range(5,i,-1) :  # 1,3
            print(' ',end=" ")
    for j in range(1,i+1):  # 5,6 
        print('*',end=" ")  # * 
    print()
"""

# 10 :
"""
for i  in range (1,6):  # 2, 6 
    for k in range(5,i,-1) :  # 1,3
            print(' ',end="")
    for j in range(1,i+1):  # 5,6 
        print('*',end=" ")  # * 
    print()

"""

# 12 : 
for i  in range (1,6):  # 2, 6 
    for k in range(5,i,-1) :  # 1,3
            print(' ',end="")
    for j in range(1,i+1):  # 5,6 
        print('*',end=" ")  # * 
    print()
for i  in range (1,6):  # 3, 6  
    for k in range(1,i) :  # 1,3
        print(' ',end="")
    for j in range(5,i-1,-1): # 5 ,2  
        print('*',end=" ")  
    print()                 
