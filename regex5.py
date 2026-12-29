import re

'''Some more metacharacters'''

message = "Python is a programming language"
pattern = r"[a-z]{8}"
match_obj = re.search(pattern, message)
print(match_obj) #programm

'''The caret (^) metacharacter searches for a particular pattern *only* at the 
start of the string.'''

pattern = r"^[a-z]{8}"
match_obj = re.search(pattern, message)
print(match_obj) #None

'''The Dollar($) metacharacter searches for a particular pattern *only* at the end of the string'''

pattern = r"[a-z]{8}$"
match_obj = re.search(pattern, message)
print(match_obj) #language

message = "abc123@gmail., Some random text and special symbols"
'''the group (word1 | word2) searches for either word1 or word2'''

pattern = r"(com|Some)"
match_obj = re.search(pattern, message)
print(match_obj) #<'Some', span = (14-18)>

'''The difference between the round braces and the square braces is that round braces 
search strictly for that entire pattern and return its first occurence
in the message and square braces even if the starting letter of the pattern is matched 
it will return its first occurence'''

message = "ishaan is a good boy"
pattern = r"[is]" 
match_obj = re.search(pattern, message)
print(match_obj) #<span = (0, 1), match = 'i'>

message = "ishaan is a good boy"
pattern = r"(is)" 
match_obj = re.search(pattern, message)
print(match_obj) #<span = (0, 2), match = 'is'>

