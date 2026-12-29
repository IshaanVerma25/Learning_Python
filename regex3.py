import re

#A raw string is a string in which we insert an r before the main string eg:- r""
#What an r does is? If there is any special character present in the main string, then that special character will 
#not take its effect. For eg:-

pattern = "cambridge\newYork"
print(pattern)  #cambridge
                #ewYork

pattern = r"cambridge\newyork"
print(pattern) #cambridge\newyork

#\d and \D : 
#\d is used to represent any digit [0-9] 

message = "Python is a programming language. 3.14 is the current version"
pattern = r"\d.\d\d"
match_obj = re.search(pattern, message)
print(match_obj)  #<re.Match object; span=(34, 38), match='3.14'>

#\D is used to represent any character except a digit [0-9]
pattern = r"\D.\D\D\D"
match_obj = re.search(pattern, message)
print(match_obj)  #<re.Match object; span=(0, 5), match='Pytho'>


#\s and \S : 
#\s is used to match whitespace and \n and \t
message = '''Python
is a programming language''' 
pattern = r"[a-z][a-z][a-z][a-z]\s"
match_obj = re.search(pattern, message)
print(match_obj)  #<re.Match object; span=(2, 7), match='thon\n'>

message = '''Python is a programming language''' 
pattern = r"[a-z][a-z][a-z][a-z]\s"
match_obj = re.search(pattern, message)
print(match_obj)  #<re.Match object; span=(2, 7), match='thon '>

#S is opposite of \s => it matches anything except a whitespace, \n or \t
message = '''Python is a programming language''' 
pattern = r"[a-z][a-z][a-z][a-z]\S"
match_obj = re.search(pattern, message)
print(match_obj)  #<re.Match object; span=(1, 6), match='ython'>

#\w and \W
#\w is used to match [a-z], [A-Z], [0-9] and underscore(_)
message = '''Python is a programming language'''
pattern = r"\w\w\w\w\w\w"
match_obj = re.search(pattern, message)
print(match_obj)  #<re.Match object; span=(0, 6), match='Python'>

#\W => matches anyting except [a-z], [A-Z], [0-9] and underscore(_)
message = '''Python is a programming language'''
pattern = r"\W\W\W\W\W\W"
match_obj = re.search(pattern, message)
print(match_obj)  #None
