import random

lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!@#$%^&*()-+"


def y_n(question):
    while True:
        answer = input(f"{question} (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please answer yes or no.")


length = int(input("Enter the length of the password: "))

character_sets = []
if y_n("Use lowercase letters"):
    character_sets.append(lower)
if y_n("Use capital letters"):
    character_sets.append(upper)
if y_n("Use numbers"):
    character_sets.append(numbers)
if y_n("Use symbols"):
    character_sets.append(symbols)

if not character_sets:
    raise ValueError("You must choose at least one character type.")

available_characters = "".join(character_sets)
if length > len(available_characters):
    raise ValueError(
        f"Length cannot be greater than {len(available_characters)} "
        "when characters cannot repeat."
    )

password = "".join(random.sample(available_characters, length))
print(password)