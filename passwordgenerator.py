import random
import string


def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password


length = int(input("Enter desired password length: "))
new_password = generate_password(length)
print("Generated password:", new_password)


with open("passwords.txt", "a") as file:
    file.write(new_password + "\n")
    print("Password saved to passwords.txt")