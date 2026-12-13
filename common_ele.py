def commoon_elements(list1,list2):
    mylist=[]
    for item in list1:
        if item not in mylist and item in list2:
            mylist.append(item)

    return mylist

list1 = list(map(int, input("enter your numbers\n").split()))
list2 = list(map(int, input("enter your numbers\n").split()))

mylist= commoon_elements(list1,list2)
print(mylist)


