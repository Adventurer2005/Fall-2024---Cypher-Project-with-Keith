import math
#Last edited November 4, 2024 at 6:50pm

def encrypt(raw):
    encryption = ""
    for i in range(0, len(raw), 2):
        encryption += chr(ord(raw[i])*256+ord(raw[i+1]))
    return encryption

def decrypt(raw):
    decryption = ""
    for i in raw:
        decryption += chr(math.floor(ord(i)/256))
        decryption += chr(ord(i)%256)
    return decryption

def main():
    command = input("Encrypt or Decrypt? ")
    message = input("\nMessage:\n")
    if command.lower() == "encrypt":
        if len(message)%2:
            message += " "
        print("\nEncryption:", encrypt(message), sep="\n")
    elif command.lower() == "decrypt":
        print("\nDecryption:", decrypt(message), sep="\n")

if __name__ == "__main__":
    print("Caleb and Keith\'s Cipher:\n")
    main()