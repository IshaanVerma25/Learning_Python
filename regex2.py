import re

'''In this file I will be learning about the dot metacharacter and the alphanumeric metacharacter'''
message = "I am working on Python 3.14 and I also know about Python 3.13 and Python 3.12"

match_obj = re.search("[0-9][0-9]", message) #Match object always return the first occurence of the given pattern
print(match_obj)

#The Dot metacharacter is used to match any character in the in the pattern except the newline character

match_obj = re.search("[0-9].[0-9][0-9]", message)
print(match_obj)

match_obj = re.search("[A-Z].[0-9][0-9][0-9]", "My house number is C-386")
print(match_obj)

#if you want to specifically match for the dot then enclose it in square braces
match_obj = re.search(pattern = "[0-9][.][0-9][0-9]", string = message)
print(match_obj)