import re

message = "ishan 12489985  rahul 7829493672  kabir 38649201938 3.14 3.13 123456789102988273726446576"

'''Suppose we want to print all the numbers'''
pattern = r"\d+"
match_obj = re.findall(pattern, message) #re.findall() returns all the patterns as a list
print(match_obj)

'''Suppose we want to print only all the phone numbers.
So, Phone numbers must be greater than or equal to 7 atleast'''

pattern = r"\d{7,}"
match_obj = re.findall(pattern, message)
print(match_obj)

'''Suppose we want to print all numbers greater that 7 and less than 15'''
pattern = r"\d{7,15}"
match_obj = re.findall(pattern, message)
print(match_obj)

#\b acts as a boundary metacharacter

pattern = r"\d{7,15}\b" #this will select the pattern from the last 
match_obj = re.findall(pattern, message)
print(match_obj)

pattern = r"\b\d{7,15}\b" #this will entirely remove the pattern exceeding the range of 15 or is below 7 
match_obj = re.findall(pattern, message)
print(match_obj)

pattern = r"\b\d{7,15}\b" #this will entirely remove the pattern exceeding the range of 15 or is below 7 
match_objects_iter = re.finditer(pattern, message)
print(match_obj)

for obj in match_objects_iter : 
    print(obj)


