import functools
from functools import reduce

countries = ["Estonia", "Finland", "Sweden", "Denmark", "Norway", "Iceland"]
names = ["Asabeneh", "Lidiya", "Ermias", "Abraham"]
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def countries_with_land(country):
    return "land" in country


result = list(filter(countries_with_land, countries))
print(result)


# filter countries with six characters
def count_with_six_char(country):
    return len(country) == 6


result = list(filter(count_with_six_char, countries))
print(result)


##more than 6
def count_with_six_char(country):
    return len(country) > 6


result = list(filter(count_with_six_char, countries))
print(result)


# countries starting with E
def countries_starting_with_E(country):
    return country.startswith("E")


result = list(filter(countries_starting_with_E, countries))
print(result)

# Chain two or more list iterators (eg. arr.map(callback).filter(callback).reduce(callback))


def square(x):
    return x**2


def is_even(x):
    return x % 2 == 0


def add(x, y):
    return x + y


result = reduce(add, filter(is_even, map(square, numbers)))
print(result)

#reduce(callback, filter(callback, map(callback, iterable)))
"""
numbers

↓

map(square)

↓

[1,4,9,16,25,36,49,64,81,100]

↓

filter(is_even)

↓

[4,16,36,64,100]

↓

reduce(add)

↓

220"""