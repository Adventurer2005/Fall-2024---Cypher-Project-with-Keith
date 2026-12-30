import random

def getKey(raw):
    chars = []
    for i in range(161, 55204):
        chars.append(chr(i))
    words = {}
    word = ""
    line = 0
    for char in raw.lower():
        if ord(char) >= 97 and ord(char) <= 122:
            word += char
        else:
            if len(word):
                if not word in words.values():
                    uni = random.randint(0, len(chars))
                    chars.pop(uni)
                    words[chr(uni)] = word
                else:
                    pass
                word = ""
            else:
                pass
    return words

with open("pg10.txt", encoding="utf-8") as source:
    raw = source.read()
key = getKey(raw)
for i in key.items():
    print(i)
with open("key.txt", "w", encoding="utf-8") as infile:
    for i in key.items():
        infile.write(i[0]+"\t"+i[1]+"\n")