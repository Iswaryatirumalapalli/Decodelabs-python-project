import random
import string

while True:
    print("\n----- RANDOM PASSWORD GENERATOR -----")

    length = int(input("Enter password length: "))

    characters = string.ascii_letters + string.digits

    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("Generated Password:", password)

    choice = input("\nGenerate another password? (yes/no): ")

    if choice.lower() != "yes":
        print("Thank you!")
        break