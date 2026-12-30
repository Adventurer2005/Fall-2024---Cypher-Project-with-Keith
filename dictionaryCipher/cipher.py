# Last updated November 9, 2024 at 23:21.
def encrypt(raw, dictionary):
    encryption = ""
    word = ""
    caps = 0
    for i in raw:
        low = ord(i) >= 97 and ord(i) <= 122
        up = ord(i) >= 65 and ord(i) <= 90
        if up or low:
            if low:
                word += i
            elif up:
                word += i
                caps += 1
        else:
            if caps == 1:
                encryption += chr(10139)
            elif caps > 1:
                encryption += chr(10141)
            else:
                pass
            if (ord(i) >= 9 and ord(i) <= 10) or (ord(i) >= 33 and ord(i) <= 64) or (ord(i) >= 91 and ord(i) <= 96):
                if len(word) > 0:
                    encryption += chr(dictionary.index(word.lower())+161)
                else:
                    pass
                if ord(i) == 10:
                    encryption += chr(10055)
                else:
                    encryption += chr(dictionary.index(i)+161)
            else:
                if len(word) > 0:
                    encryption += chr(dictionary.index(word.lower())+161)
                else:
                    pass
            word = ""
            caps = 0
    else:
        if caps == 1:
            encryption += chr(10139)
        elif caps > 1:
            encryption += chr(10141)
        if len(word) > 0:
            encryption += chr(dictionary.index(word.lower())+161)
    return encryption

def decrypt(raw, dictionary):
    decryption = ""
    proper = False
    caps = False
    first = True
    for i in raw:
        indx = ord(i)-161
        word = dictionary[indx]
        if indx == 9893:
            decryption += "\t"
            first = True
        elif indx == 9894:
            decryption += "\n"
            first = True 
        elif indx >= 9917 and indx <= 9948:
            decryption += word
        elif indx >= 9975 and indx <= 9980:
            if indx == 9978:
                proper = True
            elif indx == 9980:
                caps = True
            else:
                decryption += word
        else:
            if not first:
                decryption += " "
            if proper:
                decryption += word.title()
            elif caps:
                decryption += word.upper()
            else:
                decryption += word.lower()
            first = False
            proper = False
            caps = False
    return decryption

def dict_create():
    try:
        with open("dictionary.txt") as file:
            raw = file.read()
    except Exception as e:
        print(e)
        wait = input("")
    word = ""
    dictionary = []
    for i in raw:
        if i != "\n":
            word += i
        else:
            dictionary.append(word)
            word = ""
    else:
        dictionary.append(word)
    return dictionary

def main():
    dictionary = dict_create()
    cont = "y"
    while cont.lower() == "y":
        print("\nWould you like to:", "[1] Encrypt text", "[2] Decrypt text", "[3] Encrypt file", sep="\n")
        option = int(input(">> "))
        if option == 1:
            message = input("\nMessage to encrypt:\n")
            print("\nEncrypted Message:", encrypt(message, dictionary), sep="\n")
        elif option == 2:
            message = input("\nMessage to decrypt:\n")
            print("\nDecrypted Message:", decrypt(message, dictionary), sep="\n")
        elif option == 3:
            file = input("\nFile name:\n")
            with open(file) as source:
                message = source.read()
            print("\nEncrypted Message:", encrypt(message, dictionary), sep="\n")
            create = input("Would you like to write this into a file? [y/n]: ")
            if create.lower() == "y":
                name = input("New file name:\n")
                with open(name, "w", encoding="utf-8") as infile:
                    infile.write(encrypt(message, dictionary))
            else:
                pass
        else:
            print(option, "is not an option.")
        cont = input("\nContinue? [y/n]: ")

if __name__ == "__main__":
    print("Caleb's Dictionary Cipher:")
    main()