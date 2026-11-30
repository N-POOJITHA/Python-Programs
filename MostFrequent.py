string=input("Enter string:")
freq={}
for ch in string:
    if ch in freq:
        freq[ch]+=1
    else:
        freq[ch]=1
max_char=""
max_count=0
for ch in string:
    if freq[ch]>max_count:
        max_char=ch
        max_count=freq[ch]
print("Most frequent character is:",max_char)