#Basic list Comperhension
nums =[1,2,3,4,5]
sqrt = []

for n in nums:
    # sqrt.append(n**2)
    #sqrt.append(n*n)
    sqrt.append(pow(n,2))

print(sqrt)
