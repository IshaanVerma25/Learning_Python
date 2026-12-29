import re

string = "Sunday Monday Tuesday Wednesday Thursday Friday Saturday"
pattern = '(day)'
replacement = 'mine'
print(re.sub(pattern, replacement, string)) #Sunmine Monmine Tuesmine Wednesmine Thursmine Frimine Saturmine

string = "Sunday Monday Tuesday Wednesday Thursday Friday Saturday"
pattern = '(day)'
replacement = 'mine'
print(re.sub(pattern, replacement, string, count = 1)) #Sunmine Monday Tuesday Wednesday Thursday Friday Saturday

string = "We are learning re module in Python. RE module lets us replace " \
"the given pattern with the required pattern."
pattern = r'\bre\b'
replacement = 'Regular Expression'
print(re.sub(pattern, replacement, string, count = 2, flags = re.IGNORECASE))
#We are learning Regular Expression module in Python. Regular Expression module lets us replace the given pattern with the required pattern.