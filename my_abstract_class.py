from abc import ABC, abstractmethod
#abc = abstract base class
#decorator = abstractclasss decorator
#Any class containing an abstract method is called an abstract class.
#An abstract method does not have an implementation of its own. 
'''An abstract method is just used to tell that every class inheriting the abstract class
must compulsorily have the abstract method'''

class Shape(ABC):
    @abstractmethod
    def area(self) : 
        pass
