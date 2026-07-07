import functools
from functools import reduce


def is_String(item):
    return isinstance(item, str)


def get_string_items(lst):
    return list(filter(is_String, lst))


data = [1, "Python", 3.14, "JavaScript", True, "Java"]
print(get_string_items(data))
# lambda func


def get_String_list(lst):
    return list(filter(lambda item: isinstance(item, str), lst))


print(get_String_list(data))


# using reduce to sum all numbers in a list
number = [1, 2, 3, 4, 5]


def add(x, y):
    return x + y


result = reduce(add, number)
print(result)


# Use reduce to concatenate all the countries and to produce this sentence: Estonia, Finland, Sweden, Denmark, Norway, and Iceland are north European countries
countries = ["Estonia", "Finland", "Sweden", "Denmark", "Norway", "Iceland"]
sentence = (
    reduce(lambda x, y: x + ", " + y, countries[:-1])
    + ", and "
    + countries[-1]
    + " are north European countries"
)
print(sentence)


# normal way
def concatenate(x, y):
    if y == countries[-1]:
        return x + ", and " + y
    return x + ", " + y


sentence = reduce(concatenate, countries)
sentence += " are north European countries"
print(sentence)

"""
Estonia

↓

Estonia, Finland

↓

Estonia, Finland, Sweden

↓

Estonia, Finland, Sweden, Denmark

↓

Estonia, Finland, Sweden, Denmark, Norway

↓

Estonia, Finland, Sweden, Denmark, Norway, and Iceland

↓

Estonia, Finland, Sweden, Denmark, Norway, and Iceland are north European countries"""
