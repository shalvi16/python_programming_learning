# #Basic list Comperhension
# #normal approach
# nums =[1,2,3,4,5]
# sqrt = []

# for n in nums:
#     #sqrt.append(n**2)
#     #sqrt.append(n*n)
#     sqrt.append(pow(n,2))

# print(sqrt)

# #list comperhension approach

# nums =[1,2,3,4,5]

# sqrt=[pow(n,2) for n in nums]
# print(sqrt)

#challenge 1 price calculator
#put 10% discount and make a new list 
prices = [100, 250, 500, 750, 1000]

new_price = [p-(p*0.10) for p in prices]
print(new_price)