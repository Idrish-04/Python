# Change the following list to a list of dictionaries:

countries = [[("Finland", "Helsinki")], [("Sweden", "Stockholm")], [("Norway", "Oslo")]]
output = [
    {
        "country": country.upper(),
        "capital": capital.upper(),
    }
    for [(country, capital)] in countries
]
print(output)


#Change the following list of lists to a list of concatenated strings:

names = [[('Idrish', 'Katwara')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
output = [
    f"{first} {last}"
    for [(first, last)] in names
]
print(output)

#lambda funct for calc y intercept
y_intercept=lambda m,x,c:m*x+c
print(y_intercept(2,3,4))
