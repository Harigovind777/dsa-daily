s  = "anagram"
t = "nagaram"
tallys = {}
tallyt = {}
for letter in s :
    if letter in tallys :
        tallys[letter]+=1
    else:
        tallys[letter]=1
for letter in t:
    if letter in tallyt:
        tallyt[letter]+=1
    else:
        tallyt[letter]=1            

if tallys == tallyt:
    print("they are equal")
else:
    print("they are not equal")    