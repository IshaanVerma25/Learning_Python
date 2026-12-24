#Docstrings are used to document the code and they are not ignored by the compiler


# Code : 
def square(x) : 
        '''This function returns the square of a number''' #Docstring should be just below or above the function definition
        print("The square of the given number is : ", x**2)
        print(square.__doc__)

square(5)

