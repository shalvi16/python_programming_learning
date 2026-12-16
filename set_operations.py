def set_operation(ls1,ls2):
    ls1 = set(ls1)
    ls2 = set(ls2)

    return ls1|ls2,ls1&ls2,ls1-ls2,ls1^ls2

a = list(map(int,input("Enter your Number\n").split()))
b = list(map(int,input("Enter your Number\n").split()))

result = set_operation(a,b)

print("\n")
print(f"UNION: {result[0]}")
print(f"Common Elements: {result[1]}")
print(f"Difference: {result[2]}")
print(f"Uncommon Elements: {result[3]}")
print("\n")

    