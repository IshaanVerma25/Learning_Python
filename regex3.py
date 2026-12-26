import re

#A raw string is a string in which we insert an r before the main string eg:- r""
#What an r does is? If there is any special character present in the main string, then that special character will 
#not take its effect. For eg:-

pattern = "cambridge\newYork"
print(pattern)

pattern = r"cambridge\newyork"
print(pattern)

#\d and \D : 
#\d is used to represent any digit [0-9] 

message = "Python is a programming language. 3.14 is the current version"
pattern = r"\d.\d\d"
match_obj = re.search(pattern, message)
print(match_obj)

#\D is used to represent any character except a digit [0-9]
pattern = r"\D.\D\D\D"
match_obj = re.search(pattern, message)
print(match_obj)


#\s and \S : 
#\s is used to match whitespace and \n and \t
message = '''Python
is a programming language''' 
pattern = r"[a-z][a-z][a-z][a-z]\s"
match_obj = re.search(pattern, message)
print(match_obj)

message = '''Python is a programming language''' 
pattern = r"[a-z][a-z][a-z][a-z]\s"
match_obj = re.search(pattern, message)
print(match_obj)

#S is opposite of \s => it matches anything except a whitespace, \n or \t
message = '''Python is a programming language''' 
pattern = r"[a-z][a-z][a-z][a-z]\S"
match_obj = re.search(pattern, message)
print(match_obj)

#\w and \W
#\w is used to match [a-z], [A-Z], [0-9] and underscore(_)
message = '''Python is a programming language'''
pattern = r"\w\w\w\w\w\w"
match_obj = re.search(pattern, message)
print(match_obj)

#\W => matches anyting except [a-z], [A-Z], [0-9] and underscore(_)
message = '''Python is a programming language'''
pattern = r"\W\W\W\W\W\W"
match_obj = re.search(pattern, message)
print(match_obj)
