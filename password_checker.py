def check_password(password):
    length_check = len(password) >= 8
    upper_check = any(c.isupper() for c in password)
    lower_check = any(c.islower() for c in password)
    digit_check = any(c.isdigit() for c in password)
    special_check = any(c in "!@#$%^&*" for c in password)

    print("\n--- password Strength Checker ---")
    print(f"length 8+     :{'✔' if length_check else '✘'}")
    print(f"Uppercase     :{'✔' if upper_check else '✘'}")
    print(f"Lowercase     :{'✔' if lower_check else '✘'}")
    print(f"Number        :{'✔' if digit_check else '✘'}")
    print(f"Special char  :{'✔' if special_check else '✘'}")

    score = sum([length_check, upper_check, lower_check, digit_check, special_check]) 

    if score == 5:
        print("Strength: STRONG 💪")
    elif score >= 3:
        print("Strength: MEDIUM ⚠️")
    else:
        print("Strength: WEAK ❌")
while True: 
    password = input("\nEnter a password to check (or type 'quit' to exit): ")
    if password.lower() == "quit":
        print("Goodbye!")
        break
    check_password(password)

    