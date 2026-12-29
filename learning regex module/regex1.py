import re

string = "I am working in the python 3.14 version of Python. Other versions of Python are 3.13 and 3.12"

match_obj = re.search("Python", string) 
'''re.search returns a match object that contains information about the 
span of the matched string, and the string that is to be matched'''

print(match_obj) #<re.Match object; span=(43, 49), match='Python'>