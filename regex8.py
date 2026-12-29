import re
'''The compile function is used when you want to use a specific pattern
multiple times. So, compiling the function beforehand will be wise in the 
sense that the re.search(), re.findall(), re.finditer() functions wont have
to compile the pattern internally again and again whenever they are called. 
Hence, it is a handy optimization.'''

message = "Ishan 0237472079 Akshat 0947238750 Vasu 2037501810"
pat = r"\d{10}"
pat_compiled = re.compile(pat)
print(pat_compiled)
print(type(pat_compiled))

print(re.findall(pat_compiled, message))


