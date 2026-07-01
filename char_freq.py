# def char_freq(text):
#     freq = {}
#     for char in text:
#         if char in freq:
#             freq[char] += 1
#         else:
#             freq[char] = 1
#     return freq

# text = "hello world"
# result = char_freq(text)
# for char, count in result.items():
#     print(f"{char}: {count}")

def char_freq(text):
    freq ={}
    for char in text:
        if char in freq:
            freq[char]+=1
        else:
            freq[char]=1
    return freq

text ="Rabbani"
print(char_freq(text))