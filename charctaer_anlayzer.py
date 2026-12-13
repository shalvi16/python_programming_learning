def character_analyzer(word):
    counter={}
    sorted_counter={}
    first_unich = None 




    for ch in word:
        counter[ch]=counter.get(ch,0)+1
    sorted_counter= sorted(counter.items() ,key = lambda x: x[1],reverse = True)

    for ch in word :
        if counter[ch]== 1:
            first_unich = ch 
            break
    

    return counter ,sorted_counter,first_unich

word = input("enter your word\n")
result = character_analyzer(word)

print(f"{result[1]}")
print(f"First Unique Character: {result[2]}")