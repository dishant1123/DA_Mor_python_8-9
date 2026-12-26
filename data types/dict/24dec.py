# dict : mutable -----> change   -----> key value pair  ----> key : immutable , value : mutable

"""
d1={"phy" :90 ,"maths":89}
print(d1)
print(type(d1)) 

d2={90 : 78 , 67 : "mahir"}
print(d2)
print(type(d2)) 
"""
# update  : 

"""
d1={"phy" :90 ,"maths":89}
d1['phy'] =78
print(d1)
"""

# add in dict : 

"""
d1={"phy" :90 ,"maths":89}
d1['com'] =99
print(d1)
"""

# slicing  : dict can't  access by index number so  no  slicing  possible  in dict .
"""
d1={"phy" :90 ,"maths":89}
print(d1[1])
"""

# built in function : len min max sorted 
# d1={"phy" :9 ,"maths":89}
"""d1={89 : 45 , 67 :12}

print(len(d1))
print(min(d1))
print(max(d1))
print(sorted(d1))  # asc to desc 
"""

# dict  : list

"""d1={
    "phy" : [67,78,90,55,99],
    "maths" :[90,89,66,55,88],
    "com"  : [99,90,91,92,93]
    }

print(d1)
d1['phy'][3]=200
d1['com'][-2]=89 
d1['maths'].append(99)
print(d1)
""" 

# dict  : tuple  : 

"""d2={
    "phy" : (67,78,90,55,99),
    "maths" :(90,89,66,55,88),
    "com"  : (99,90,91,92,93)
    }

print("original dict : ",d2)
d2['com'][2] =93 
print(d2)
"""

# methods : 

d1={"phy" :90 ,"maths":89}

# d2 =d1.copy()
# d1['com'] =99
# print("d1 : ",d1)
# print("d2 :",d2)

# d1.clear()
# print(d1)

# print(d1.keys())
# print(d1.values())
# print(d1.items())

# print(d1.get("phy"))  # arg give  key answer value 

# d2={"pradeep" :90 ,"heavy_driver" :78}
# d1.update(d2)
# print(d1)
 
# fromkeys  : 

# l1=["zuber","mahir","pradeep"]  
# # output  :  {"zuber" :100,"mahir" :100,"pradeep" :100}

# result =dict.fromkeys(l1,100)
# print(result)

# pop ,pop item : 

# d1={"phy" :90 ,"maths":89}

# # print(d1.pop("phy"))  # compuslory  arg  
# d1.pop("phy")
# print(d1)

"""d1={"phy" :90 ,"maths":89,"s.s" :88}
d1.popitem()  # remove  last  key  and  value pair 
print(d1)
"""

"""
task :1 

ask user to enter the  5 student name and marks  and store  in to the  dict . 
input   : pradeep  90 
          jeet     78 
          mahir    99
          zuber    88
          harsh    77
output : {"pradeep" :90 ,"jeet" :78 ,"mahir" :99,"zuber" :88,"harsh" :77}

task :2 above que  sort on basis  of marks. 
input   : pradeep  90 
          jeet     78 
          mahir    99
          zuber    88
          harsh    77
output : {"harsh" :77,"jeet" :78 ,"zuber" :88,"pradeep" :90 ,"mahir" :99}

hint  : 
d1 ={"pradeep" :90 ,"jeet" :78 ,"mahir" :99,"zuber" :88,"harsh" :77}

result = (sorted(d1.values())  =====>[77,78,88,90,99]
d2={}
for i , j in d1.items():   # pradeep 90 
    for k in result  : # [77,78,88,90,99] 
        if j == k : 90 ==77

"""

