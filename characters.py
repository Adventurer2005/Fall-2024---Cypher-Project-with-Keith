import math
with open("psalm54.txt", encoding="utf-8") as file:
    raw = file.read()
print(raw)
for i in raw:
    print(ord(i))
decryption = ""
for i in raw:                                   #We iterate through each character
    decryption += chr(math.floor((ord(i))/128))   #Here we get our first ASCII character from the Unicode character
    decryption += chr((ord(i))%128)               #Here we get our second ASCII character from the Unicode character
print(decryption)