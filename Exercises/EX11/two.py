def slope(x2, x1, y2, y1):
    if x2 - x1 == 0:
        return "slope is undefined"
    return (y2 - y1) / (x2 - x1)


print(slope(21, 34, 112, 5))


# quadratic
def eq(a, b, c):
    if a == 0:
        if b != 0:
            return (-c / b,)
        return "infinitely many solutions" if c == 0 else "no solution"
    d = b**2 - 4 * a * c

    if d > 0:
        x1 = (-b + d**0.5) / (2 * a)
        x2 = (-b - d**0.5) / (2 * a)
        return (x1, x2)
    elif d == 0:
        x = -b / (2 * a)
        return (x,)
    else:
        return "no solution"


print(eq(1,-5,6))


#
def print_list(lst):
    for i in lst:
        print(i)
(print_list(["python","pwyhh","css"]))


#
# 9. Reverse list using loops

def reverse(arr):
    reversed=[]
    for i in range(len(arr)-1,-1,-1):
        reversed.append(arr[i])
    return reversed
    
print(reverse([1, 2, 3, 4, 5]))


