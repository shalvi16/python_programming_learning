def remove_dub(mylist):
    clean_list =[]
    for item in mylist:
        try:
            item = int(item)
        except ValueError:
            try:
                item = float(item)
            except ValueError:
                pass

        if item not in clean_list:
            clean_list.append(item)

    return clean_list

mylist = input("enter Your elements\n").split()



clean_list = remove_dub(mylist)
print(clean_list)