import math

def decimal(raw):
    lst = []
    for i in raw:
        lst.append(ord(i))
    return lst

def character(lst):
    convert = ""
    for i in lst:
        convert += chr(i)
    return convert

def encrypt(lst):
    encryption = []
    for j in range(0, len(lst), 2):
        encryption.append(lst[j]*256+lst[j+1])
    return encryption

def decrypt(lst):
    decryption = []
    for k in lst:
        decryption.append(math.floor(k/256))
        decryption.append(k%256)
    return decryption

def encrypter(message):
    rawList = decimal(message)
    encryptList = encrypt(rawList)
    encryption = character(encryptList)
    return encryption

def decrypter(message):
    rawEncryptList = decimal(message)
    decryptList = decrypt(rawEncryptList)
    decryption = character(decryptList)
    return decryption

def main():
    command = input("Encrypt or Decrypt? ")
    if command.lower() == "encrypt":
        message = input("Input: ")
        if len(message)%2 != 0:
            message += " "
        encryption = encrypter(message)
        print("Encryption:", encryption)
    elif command.lower() == "decrypt":
        message = input("Input: ")
        decryption = decrypter(message)
        print("Decryption:", decryption)
    else:
        print(f"{command} is not a valid command.")

if __name__ == "__main__":
    print("Caleb and Keith\'s Cipher\n")
    main()
