def character_analyzer(word):
    counter={}
    sorted_counter={}
    first_unich = None 
    first_repch = None
    most_fqch = None




    for ch in word:
        counter[ch]=counter.get(ch,0)+1
    sorted_counter= sorted(counter.items() ,key = lambda x: x[1],reverse = True)

    for ch in word :
        if counter[ch]== 1:
            first_unich = ch 
            break
    
    for ch in word :
        if counter[ch] > 1:
            first_repch = ch
            break
    
    most_fqch = max(counter,key = counter.get , default= None)



    return counter ,sorted_counter,first_unich,first_repch,most_fqch

word = input("enter your word\n")
result = character_analyzer(word)

print("\n")
print(f"Counter: {result[0]}")
print(f"First Unique Character: {result[2]}")
print(f"First Repeating Character: {result[3]}")
print(f"Most Frequent Character: {result[4]}")
print("\n")