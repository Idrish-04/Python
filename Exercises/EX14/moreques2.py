"""
Declare a function called categorize_countries that returns a list of countries with some common pattern
(you can find the countries list in this repository as countries.js(eg 'land', 'ia', 'island', 'stan')).
"""
import cnt
from cnt import countries


def categorize_countries(countries, pattern):
    return [country for country in countries if pattern.lower() in country.lower()]
print(categorize_countries(countries, 'land'))
print("****" \
"*****" \
"*****")
print(categorize_countries(countries, 'ia'))
print("****" \
"*****" \
"*****")
print(categorize_countries(countries, 'island'))
print("****" \
"*****" \
"*****")
print(categorize_countries(countries, 'stan')) 


