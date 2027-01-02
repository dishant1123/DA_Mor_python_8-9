# method : 
s1="my name is Pradeep Shah."

"""print(s1.capitalize()) # it will convert the first letter of the string into capital letter.
print(s1.title())  # it will convert the first letter of each word into capital letter.
print(s1.upper())  # it will convert all the letters of the string into capital letter.
print(s1.lower())  # it will convert all the letters of the string into small letter.
print(s1.swapcase())  # it will convert all the small letters into capital letters and vice versa. 
print(s1.casefold())  # it will convert all the letters of the string into small letter.
"""

# count : 
"""
s1="my name is Pradeep Shah."

print(s1.count('a'))
print(s1.count('a',5,15))
"""
#index ,rindex ,find ,rfind :
s1="my name is Pradeep Shah."

"""print(s1.index('a'))
print(s1.index('n'))
print(s1.index("name"))
print(s1.index("deep"))

print(s1.find('a'))
print(s1.find('n'))
print(s1.find("name"))
print(s1.find("deep"))


print(s1.rindex('a'))
print(s1.rindex('a',2,15)) 
print(s1.rfind('a'))
print(s1.rfind('a',2,15))
"""
# hw  : what is the difference between index and find method and  rindex and rfind ?

# split ,rsplit ,partition ,rpartition :

s1="my name is Pradeep Shah."

"""
print(s1.split())
print(s1.split('a'))
print(s1.split("name"))

print(s1.rsplit('a'))  # hw : difference between split and rsplit method ?


print(s1.partition('is'))  # it will split the string into 3 parts and return a tuple.
print(s1.partition(" "))  
print(s1.partition("a"))  
print(s1.rpartition('a'))
print(s1.rpartition('e'))
"""

# replace : 
"""s1="my name is daksh shah and i am live in mumbai."
# print(s1.replace("shah", "patel"))
print(s1.replace(" ", "_"))
print(s1.replace(" ", "_",1))
print(s1.replace(" ", "_",2))
print(s1.replace(" ", "_",6))
"""

# strip ,lstrip ,rstrip :

"""
s1="@@@@@@@@@@@@hey !!!    daksh    !!!!  ******** " 
print(s1)
print(s1.strip())  # remove  unnecessary  spaces  from  the  string
print(s1.lstrip('@'))  # remove  unnecessary  @  from  the  left  side  of  the  string
print(s1.rstrip("*"))  # remove  unnecessary  *  from  the  right  side  of  the  string
"""

# isupper , islower , istitle , isspace , isalpha , isdigit , isalnum : bool value 

"""s1="my name is pradeep shah."
print(s1.isupper())
print(s1.islower())
print(s1.istitle()) 
"""
# isalpha : it will return True if all the characters of the string are alphabets otherwise it will return False.

"""s2="mynameispradeepshah"
print(s2.isalpha())  # string  : a to z and A to Z  only  .

s3="mynameispradeepshah12"  #
print(s3.isalnum())  # string  : a to z and A to Z  only  .

s4="12344"
print(s4.isdigit())  # string  : 0 to 9 only  .
"""

# task  : 1 
"""
ask user  to enter the  password : 
1. password length should be 8 to 16 characters.
2. password should contain at least one uppercase letter.
3. password should contain at least one lowercase letter.
4. password should contain at least one digit.
5. password should contain at least one special character.

input  : Pradeep@123
output : valid password
"""


