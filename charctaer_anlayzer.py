#character anlayzer to find first unique character , most frequent character ,second most frequent character,first repeating character
def character_analyzer(word):
    counter={}
    first_unich = None 
    first_repch = None
    most_fqch = None
    second_highest = 0
    sec_most_fqch = None


    for ch in word:
        counter[ch]=counter.get(ch,0)+1

    for ch in word :
        if counter[ch]== 1:
            first_unich = ch 
            break
    
    for ch in word :
        if counter[ch] > 1:
            first_repch = ch
            break
    
    most_fqch = max(counter,key = counter.get , default= None)

    if most_fqch is not None :
        highest = counter[most_fqch]

        for ch ,count in counter.items():
            if highest > count > second_highest:
                second_highest = count 
                sec_most_fqch = ch 
                


    return counter ,first_unich,first_repch,most_fqch,sec_most_fqch

word = input("enter your word\n")
result = character_analyzer(word)

print("\n")
print(f"Counter: {result[0]}")
print(f"First Unique Character: {result[1]}")
print(f"First Repeating Character: {result[2]}")
print(f"Most Frequent Character: {result[3]}")
print(f"Second Most frequent Character: {result[4]}")
print("\n")