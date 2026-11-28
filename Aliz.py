import string
import secrets
import os

FILE_NAME = "passwords.txt"


def generate_password(length=16, use_upper=True, use_lower=True, use_digits=True, use_symbols=True):
    character_pool = ""

    if use_upper:
        character_pool += string.ascii_uppercase
    if use_lower:
        character_pool += string.ascii_lowercase
    if use_digits:
        character_pool += string.digits
    if use_symbols:
        character_pool += "!@#$%^&*()-_=+[]{};:,.<>/?"

    if not character_pool:
        raise ValueError("Hadaghal yeki az gozineha bayad faal bashad")

    password = ''.join(secrets.choice(character_pool) for _ in range(length))
    return password


def save_password(password):
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(password + "\n")


def show_saved_passwords():
    if not os.path.exists(FILE_NAME):
        print("\n❌ hanoz hich ramzi zakhire nashode.")
        return

    print("\n📂 Saved passwords:")
    print("------------------------------")

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        passwords = file.readlines()

    if not passwords:
        print("❌ The file is empty.")
        return

    for i, pwd in enumerate(passwords, start=1):
        print(f"{i}. {pwd.strip()}")


def create_passwords():
    length = int(input("\nPassword length(tool ramz): "))

    lower = input("Horof kochak? (y/n): ").lower() == "y"
    upper = input("Horof bozorg? (y/n): ").lower() == "y"
    digits = input("Aadad? (y/n): ").lower() == "y"
    symbols = input("Character khaas (y/n): ").lower() == "y"

    count = int(input("Chand raamz sakhte shavad? "))

    print("\n🔐 Generating passwords:")
    print("------------------------------")

    for i in range(count):
        pwd = generate_password(length, upper, lower, digits, symbols)
        print(f"{i+1}. {pwd}")
        save_password(pwd)

    print("\n✅ Password saved!")


def main_menu():
    while True:
        print("\n==============================")
        print(" 🔐 Password Generator ")
        print("==============================")
        print("1️⃣: Sakht ramz jadid")
        print("2️⃣: Namayesh ramzhay sakhte shode")
        print("3️⃣: Exit")

        choice = input("\nYour choice: ")

        if choice == "1":
            create_passwords()
        elif choice == "2":
            show_saved_passwords()
        elif choice == "3":
            print("\n👋 Exit.Good luck!")
            break
        else:
            print("❌ Invalid choice.")


main_menu()
