countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def to_upper(country):
    return country.upper()
result=list(map(to_upper,countries))
print(result)

#using map
def square(x):
    return x**2
squared_numbers=list(map(square,numbers))
print(squared_numbers)