countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def to_upper(country):
    return country.upper()
result=list(map(to_upper,countries))
print(result)

def square(x):
    return x**2
square_numbers=list(map(square,numbers))
print(square_numbers)

def to_upper(name):
    return name.upper()
result=list(map(to_upper,names))
print(result)
