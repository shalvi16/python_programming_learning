def pass_valid():
    while True:
        passw = input("enter your password:\n")

        if len(passw) < 8 :
            print("Minimum 8 charcter required:")
            continue
        
        has_space = any(ch.isspace() for ch in passw)   
         
        if has_space:
            print("Spaces are not allowed")
            continue

        has_upper = any(ch.isupper() for ch in passw)
        has_lower = any(ch.islower() for ch in passw)
        has_digit = any(ch.isdigit() for ch in passw) 
        has_special = any(not ch.isalnum() for ch in passw)


        if all([has_upper,has_special,has_lower,has_digit]):
            return passw
        
        print("pls fulfill all the conditions")

password =  pass_valid()

print("Password accepted")

