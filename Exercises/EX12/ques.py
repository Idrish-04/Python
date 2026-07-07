"""Write a function which generates a six digit/character random_user_id.
print(random_user_id()) '1ee33d'"""
import random
import string
from xml.dom.pulldom import CHARACTERS

def random_user_id():
    characters = string.ascii_lowercase + string.digits
    return ''.join(random.choices(characters, k=6))

print(random_user_id())
def user_id_gen_by_user():
    char_count=int(input("Enter number of characters: "))
    id_count=int(input("Enter number of IDs: "))
    characters=string.ascii_letters + string.digits
    for _ in range(id_count):
        user_id="".join(random.choice(characters) for _ in range(char_count))
        print(user_id)
user_id_gen_by_user()