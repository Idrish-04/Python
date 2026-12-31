"""Write a function which generates a six digit/character random_user_id.
print(random_user_id()) '1ee33d'"""
import random
import string

def random_user_id():
    characters = string.ascii_lowercase + string.digits
    return ''.join(random.choices(characters, k=6))

def user_id_gen_by_user():
    try:
        char_count = int(input("Enter number of characters: "))
        id_count = int(input("Enter number of IDs: "))
    except ValueError:
        print("Enter whole numbers.")
        return
    if char_count <= 0 or id_count < 0:
        print("Character count must be positive and ID count must be nonnegative.")
        return
    characters = string.ascii_letters + string.digits
    for _ in range(id_count):
        print("".join(random.choice(characters) for _ in range(char_count)))


if __name__ == "__main__":
    print(random_user_id())
    user_id_gen_by_user()
