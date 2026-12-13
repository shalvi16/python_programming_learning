def character_analyzer(word):
    counter={}
    sorted_counter={}
    for ch in word:
        counter[ch]=counter.get(ch,0)+1
    sorted_counter= sorted(counter.items() ,key = lambda x: x[1],reverse = True)

    return counter ,sorted_counter

word = input("enter your word\n")
result = character_analyzer(word)

print(f"{result[1]}")