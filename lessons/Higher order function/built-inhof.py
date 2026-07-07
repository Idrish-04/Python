# syntax map(function, iterable)
import functools
from functools import reduce
numbers = [1, 2, 3, 4, 5]


def square(x):
    return x**2


numbers_squared = list(map(square, numbers))
print((numbers_squared))

# with lambda function
numbers_squared_lambda = list(map(lambda x: x**2, numbers))
print((numbers_squared_lambda))

# example 3
names = ["John", "Jane", "Doe"]


def change_to_upper(name):
    return name.upper()


names_upper = list(map(change_to_upper, names))
print(names_upper)

# lambda function
names_upper_lambda = list(map(lambda name: name.upper(), names))
print(names_upper_lambda)


# Python -Filter function-The filter() function calls the specified function ,
# which returns boolean for each item of the specified iterable (list).
# It filters the items that satisfy the filtering criteria.
# filter(function,iterable)
numbers = [1, 2, 3, 4, 5,6,7,8,9,10]
def is_even(x):
    if x%2==0:
        return True
    
    return False
even_numbers=list(filter(is_even,numbers))
print(even_numbers)


#To filter long namee
names=["Alice", "Bob", "Charlie", "David", "Eve"]
long_names=list(filter(lambda name:len(name)>3,names))
print(long_names)



#PYTHON REDUCE FUNCTION-The reduce() function is used to apply a particular function passed in its argument to all of the list elements mentioned in the sequence passed along.
numbers=['1','2','3','4','5']
def add_two_numbers(x,y):
    return int(x)+int(y)
total=reduce(add_two_numbers,numbers)
print(total)