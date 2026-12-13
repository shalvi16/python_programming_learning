def character_analyzer(word):
    counter={}
    for ch in word:
        counter[ch]=counter.get(ch,0)+1

    return counter

word = input("enter your word\n")
result = character_analyzer(word)

print(result)