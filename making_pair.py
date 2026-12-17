def making_pair(nums,t):

    pairs =[]
    seen = set()
    for n in nums:
        r = t - n

        if r in seen:
            pair = (min(n,r),max(n,r))

            if pair not in pairs:
                pairs.append(pair)

        seen.add(n)

    return pairs

while True:
    try:
        nums = list(map(int,input("enter your numbers:\n").split()))
        
        if len(nums)< 2:
            print("At least Two numbers is required:\n")

            continue
        break

    except ValueError:
        print("enter valid integers:")

while True:
    try: 
        t = int(input("enter your target number:\n"))
        break

    except ValueError:
        print("please enter a valid target:")

result = making_pair(nums,t)
print(result)