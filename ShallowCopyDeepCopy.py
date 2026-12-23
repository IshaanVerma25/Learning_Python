lst1 = [1, 2, 3, 4]
lst2 = lst1  #Shallow Copy
lst2[1] = 1000 
print("lst2 after changing the 1st index in the shallow copy lst2 is: ",lst2)  #[1, 1000, 3, 4]
print("lst1 after changing the 1st index in the shallow copy lst2 is: ",lst1)  #[1, 1000, 3, 4]

lst3 = [[1, 2, 3, 4], [5, 6, 7, 8]]
lst4 = lst3  #Shallow copy creates a copy that shares the same memory location
lst4[1][2] = 9
print("lst4 after making changes at (1,2) position is : ", lst4)
print("lst3 after making changes at (1,2) position is : ", lst3)

lst3.append([9, 10, 11, 12])
print("lst4 after appending [9, 10, 11, 12]", lst4)
print("lst3 after appending [9, 10, 11, 12]", lst3)

import copy
lst1 = [[1, 2, 3, 4], [5, 6, 7, 8]]
lst2 = copy.deepcopy(lst1) #Deep copy creates a copy that has a different memory location
lst2[0][1] = 100
print("lst2 after changing the 1st index in the deep copy is : ", lst2)
print("lst1 after changing the 1st index in the deep copy lst2 is: ",lst1) 
lst2.append([9, 10, 11, 12])
print("lst2 after appending [9, 10, 11, 12] : ", lst2)
print("lst1 after appending [9, 10, 11, 12] : ", lst1)
