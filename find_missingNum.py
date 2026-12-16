#find missing number from the list b/w the loweset and highest num
def findmissing_num(mylist):
    if not mylist:
        return []
    
    range_set = set(range(min(mylist),max(mylist)))
    missing_num = sorted(range_set-set(mylist))
    return missing_num

ls = list(map(int,input("Enter your Numbers\n").split()))

missing_num = findmissing_num(ls)

print(missing_num)
