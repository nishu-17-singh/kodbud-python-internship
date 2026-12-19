import re

def check_password_strength(password):
    has_length = len(password) >= 8
    has_upper = bool(re.search(r"[A-Z]", password))
    has_number = bool(re.search(r"\d", password))
    has_special = bool(re.search(r"[^A-Za-z0-9]", password))

    if has_length and has_upper and has_number and has_special:
        return "Strong"
    return "Weak"

if __name__ == "__main__":
    pwd = input("Enter password: ")
    print(check_password_strength(pwd))