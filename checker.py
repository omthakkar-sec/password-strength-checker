import string

COMMON_PASSWORDS = {"123456", "password", "12345678", "qwerty", "abc123", "iloveyou", "admin", "welcome"}

def check_password_strength(password):
    if password.lower() in COMMON_PASSWORDS:
        return "VERY WEAK (Found in common data breaches!)"

    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("- Make it at least 12 characters long")

    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("- Add uppercase letters (A-Z)")

    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("- Add lowercase letters (a-z)")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("- Add numbers (0-9)")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        feedback.append("- Add special symbols (!@#$%)")

    levels = {0: "WEAK", 1: "WEAK", 2: "WEAK", 3: "MODERATE", 4: "MODERATE", 5: "STRONG", 6: "VERY STRONG"}
    result = f"Strength: {levels[score]} ({score}/6)"
    if feedback:
        result += "\nSuggestions:\n" + "\n".join(feedback)
    return result

if __name__ == "__main__":
    pwd = input("Enter a password to test: ")
    print("\n" + check_password_strength(pwd))
