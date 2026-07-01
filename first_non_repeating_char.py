def char_freq(text):
    freq ={}
    for char in text:
        if char in freq:
            freq[char]+=1
        else:
            freq[char]=1
    return freq

def non_repeating_char(text):
    arr=char_freq(text)
    for i in text:
        if arr[i] ==1:
            return i

text ="Rrabbani".lower()
print(char_freq(text))
print(non_repeating_char(text))