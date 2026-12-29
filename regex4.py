import re

message = "Python is a programming language. The current version of Python is 3.14"
#{n} after a special character is used to specify how many times that particular character should be repeated
pattern = r"\w{4}"
match_obj = re.search(pattern, message)
print(match_obj) #<re.Match object; span=(0, 4), match='Pyth'>

pattern = r"[A-Z][a-z]{5}" #{5} will search for the last metacharacter out of the two ie [a-z]
match_obj = re.search(pattern, message)
print(match_obj) #<re.Match object; span=(0, 6), match='Python'>

pattern = r"[A-Z][a-z]{2,5}" #{2,5} means minimum 2 and maximum 5 occurences of [a-z] should be there
match_obj = re.search(pattern, message)
print(match_obj) #<re.Match object; span=(0, 6), match='Python'>

#+ matches one or more repitions of the previous pattern:
pattern = r"[A-Z][a-z]+" 
match_obj = re.search(pattern, message)
print(match_obj) #<re.Match object; span=(0, 6), match='Python'>

message = "i am currently studying in HBTU Kanpur. However, the best institute in Kanpur in IIT Kanpur"
#? is used to match 0 or 1 repitions of the previous pattern
pattern = r"[A-Z][a-z]?"
match_obj = re.search(pattern, message)
print(match_obj) #<re.Match object; span=(27, 28), match='H'>

#* is used to match 0 or more repitions of the previous pattern
pattern = r"[A-Z]*"
match_obj = re.search(pattern, message)
print(match_obj)  #<re.Match object; span=(0, 0), match=''>

pattern = r"[A-Z]+"
match_obj = re.search(pattern, message)
print(match_obj)  #<re.Match object; span=(27, 31), match='HBTU'>
