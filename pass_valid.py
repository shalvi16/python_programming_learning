def pass_valid():
    while True:
        passw = input("enter your password:\n")

        has_upper = False
        has_lower = False
        has_special = False
        has_digit = False
        has_space = False

        if len(passw) < 8 :
            print("Minimum 8 charcter required:")
            continue
        
        for content in passw :
            if content.isspace():
                has_space = True
            elif content.isupper():
                has_upper = True
            elif content.islower():
                has_lower = True
            elif content.isdigit():
                has_digit = True
            elif not content.isalnum():
                has_special= True

        if has_space:
            print("Spaces are not allowed")
            continue

        if has_upper and has_special and has_lower and has_digit:
            return passw
        else:
            print("pls fulfill all the conditions")

password =  pass_valid()

print(f"Password accepted")

