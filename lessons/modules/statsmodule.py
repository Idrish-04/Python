from statistics import *
ages=[20,12,21,22,33]
print(mean(ages))
print(median(ages))
print(mode(ages))
print(stdev(ages))

import math
print(math.pi)           # 3.141592653589793, pi constant
print(math.sqrt(2))      # 1.4142135623730951, square root
print(math.pow(2, 3))    # 8.0, exponential function
print(math.floor(9.81))  # 9, rounding to the lowest
print(math.ceil(9.81))   # 10, rounding to the highest
print(math.log10(5))     # 2, logarithm with 10 as base
print(help(math))
print(dir(math))

from math import pi as P,sqrt,log10,pow,ceil
print(P)
print(sqrt(2))
print(log10(112))
print(pow(2,2))
print(ceil(911.2))