import random

LOWER = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
UPPER = ["A", "B", "C", "D", "C", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
DIGITS = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
SPECIAL = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "[", "]", "{", "}", "|", ";", ":", "\", "]

def word_in_file(word, filename, case_sensitive=False):
    """Checks if a word exists in a file line by line."""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            if case_sensitive:
                return word in [line.strip() for line in f]
            else:
                return word.lower() in [line.strip().lower() for line in f]
    except FileNotFoundError:
        print(f"File '{filename}' not found. Skipping dictionary check.")
        return False

def word_has_character(word, character_list):
    """Checks if a word contains any character from a given list."""
    return any(char in character_list for char in word)

def word_complexity(word):
    """Calculates a complexity score based on character types present."""
    complexity = 0
    if word_has_character(word, LOWER): complexity += 1
    if word_has_character(word, UPPER): complexity += 1
    if word_has_character(word, DIGITS): complexity += 1
    if word_has_character(word, SPECIAL): complexity += 1
    return complexity

def password_strength(password, min_length=10, strong_length=16):
    """
    Analyzes password strength based on several criteria.
    Returns an integer score from 0 to 5.
    """
    # Check for common passwords and dictionary words
    if word_in_file(password.lower(), "wordlist.txt"):
        print("Password is a dictionary word and is not secure.")
        return 0
    if word_in_file(password, "toppasswords.txt", case_sensitive=True):
        print("Password is a commonly used password and is not secure.")
        return 0
    
    # Check password length
    if len(password) < min_length:
        print("Password is too short and is not secure.")
        return 1
    if len(password) >= strong_length:
        print("Password is long; its length trumps complexity. This is a good password.")
        return 5
    
    # Calculate strength based on character complexity
    complexity = word_complexity(password)
    strength = 1 + complexity
    return strength

def suggest_password(length=12):
    """Generates a random password that meets all complexity criteria."""
    all_characters = LOWER + UPPER + DIGITS + SPECIAL
    while True:
        password = ''.join(random.choice(all_characters) for _ in range(length))
        # Ensure the generated password contains all character types
        if (any(c in LOWER for c in password) and
            any(c in UPPER for c in password) and
            any(c in DIGITS for c in password) and
            any(c in SPECIAL for c in password)):
            return password

def main():
    """Main function to run the password checker."""
    print("Welcome to the Password Strength Checker!")
    print("This tool will help you determine the security of your password.")
    print("You can exit at any time by typing 'q'.")
    print("-" * 50)
    
    while True:
        password = input("Enter a password to test: ")
        if password.lower() == 'q':
            print("Exiting...")
            break
        
        strength = password_strength(password)
        print(f"Password strength: {strength}/5")
        
        if strength < 3:
            print(f"Suggested strong password: {suggest_password()}")

if __name__ == "__main__":
    main()
