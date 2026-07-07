from ctypes import c_ubyte


def sum_of_num(nums):
    return sum(nums)


def hof(f, lst):
    summation = f(lst)
    return summation


result = hof(sum_of_num, [1, 2, 3, 4, 5])
print(result)


# function as return values
def square(x):
    return x * x


def cube(x):
    return x * x * x


def absolute(x):
    return abs(x)


def higher_order_function(type):
    if type == "square":
        return square
    elif type == "cube":
        return cube
    else:
        return absolute
result=higher_order_function("square")
print(result(5))  # Output: 25
print(higher_order_function("cube")(3))  # Output: 27
print(higher_order_function("absolute")(-5))  # Output: 5