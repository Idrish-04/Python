"""Create a function returning a dictionary,
where keys stand for starting letters of countries and values are the number of country names starting with that letter.
"""

from cnt import countries


def categorize_countries(countries):
    result = {}
    for country in countries:
        first_letter = country[0]
        if first_letter in result:
            result[first_letter] += 1
        else:
            result[first_letter] = 1
    return result


print(categorize_countries(countries))


#get last ten countries from the list
def get_last_ten_countries():
    return countries[-10:]
print(get_last_ten_countries())

#first ten count
def first_ten_countries():
    return countries[:10]
print(first_ten_countries())