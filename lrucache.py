import functools
import time

@functools.lru_cache(maxsize=None)
def calculateproduct(n):
    time.sleep(3)
    return n * 5

print(calculateproduct(3)) #15
print(calculateproduct(4)) #20
print(calculateproduct(5)) #25

print(calculateproduct(3)) #Since the product of 3, 4 and 5 are already calculated
print(calculateproduct(4)) #this time the control will not enter into the function
print(calculateproduct(5)) #and retrieve and print the products of 3, 4 and 5 in 
print(calculateproduct(6)) #almost no time