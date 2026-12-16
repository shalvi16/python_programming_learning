#find missing number from the list b/w the loweset and highest num
def findmissing_num(mylist):
    range_list=[]
    for i in range(min(mylist),max(mylist)):
        range_list.append(i)

    range_list= set(range_list)
    mylist = set(mylist)

    return range_list - mylist

ls = list(map(int,input("Enter your Numbers\n").split()))

missing_num = findmissing_num(ls)

print(missing_num)
