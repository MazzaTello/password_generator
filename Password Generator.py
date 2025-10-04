import secrets
import string
import math


try:
    little_letters = list("abcdefghijklmnopqrstuvwxyz")
    big_letters = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    numbers = list("0123456789")
    special_chars = list("!@#$%^&*()_+")
    char_type = []


    def calculate_entropy(password):

        char_pool = 0

        if any(e in string.ascii_lowercase for e in password):
            char_pool += 26

        if any(e in string.ascii_uppercase for e in password):
            char_pool += 26

        if any(e in string.digits for e in password):
            char_pool += 10

        if any(e in string.punctuation for e in password):
            char_pool += 32

        entropy = math.log2(char_pool ** len(password))
        return entropy


    def check_strength(entropy):
        if entropy < 30:
            return "weak"
        elif entropy < 50:
            return "medium"
        else:
            return "strong"

    password_length = int(input("How many characters will include your password? : "))
    if password_length <= 0:
        raise ValueError("Password length must be positive!")

    valid_chars = ["A", "a", "1", "*"]


    for element in input(
        "Which type characters do you want?\n"
        "big letters = press: 'A'\n"
        "little letters = press: 'a'\n"
        "numbers = press: '1'\n"
        "special chars = press: '*'\n"
        ):
            if element not in valid_chars:
                raise ValueError(f"Invalid character '{element}' ! --> Only 'A', 'a', '1', '*' allowed.")
            char_type.append(element)


    pool = []
    if "a" in char_type:
        pool += little_letters
    if "A" in char_type:
        pool += big_letters
    if "1" in char_type:
        pool += numbers
    if "*" in char_type:
        pool += special_chars

    password = "".join(secrets.choice(pool) for _ in range(password_length))


    entropy = calculate_entropy(password)
    strength = check_strength(entropy)

    print("Password: ", password)
    print("Entropy: ",entropy,"bits")
    print("Strength:",strength)


except Exception as e:
    print("An exception occurred!", e)


