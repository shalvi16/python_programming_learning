def reuseable_func(message,minimum,maximum):
    while True:
            num = (input(message))
            try:
                num = int(num)

            except ValueError:

                try:
                    num = float(num)
                except ValueError:
                    print("enter a valid number")
                    continue
            if not(minimum <= num <= maximum):
                print(f"enter a valid number b/w {minimum} and {maximum}")
                continue

            return num
        

age = reuseable_func("Enter your age: ", 1, 120)
marks = reuseable_func("Enter your marks: ", 0, 100)
rating = reuseable_func("Enter your rating: ", 1, 5)

print(f"Age: {age}")
print(f"Marks: {marks}")
print(f"Rating: {rating}")