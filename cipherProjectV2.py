import math
# Last edited November 9, 2024 at 17:51

#Here is the encryption function
def encrypt(raw):
    encryption = ""
    for i in range(0, len(raw), 2):                         #The loop iterates through two letters in one cycle
        if ord(raw[i]) > 128 or ord(raw[i+1]) > 128:
            return "ERROR! Only encode ASCII, not Unicode."
        else:
            encryption += chr(ord(raw[i])*128+ord(raw[i+1]))    #We basically convert the ASCII letters to a number value and line the numbers up into one Unicode Character
    return encryption

#Here is the decryption function
def decrypt(raw):
    decryption = ""
    for i in raw:                                   #We iterate through each character
        decryption += chr(math.floor((ord(i))/128))   #Here we get our first ASCII character from the Unicode character
        decryption += chr((ord(i))%128)               #Here we get our second ASCII character from the Unicode character
    return decryption

def synError(command):  # This serves as a syntax error message for our command line.
    print(f"The command: \"{command}\" does not use propper syntax.")

def quitter():          # This is a quitting menu for a KeyboardInterrupt Error.
    quitting = input("\nAre you sure you want to quit? [y/n]: ")
    if quitting.lower() == "y" or quitting.lower() == "yes":
        return "quit"
    else:
        return ""

def helpMenu():         # This is our help menu for our command line.
    print("\nHelp Menu:",
          "\nCommand Syntax: { [Command] + [Encrypt or Decrypt] }",
          "\nCommand List:",
          "1. [Message] - Gets a message from the user and either Encrypts or Decrypts the message.", 
          "2. [Calibrate] - Performs the Message function and either Encrypts or Decrypts the message back.",
          "3. [File] - Either Encrypts or Decrypts text from one file to another file.",
          "4. [Quit] - Quits the Program.",
          "5. [Help] - Displays the Help Menu.", sep="\n")
    return 0


def main():
    helpMenu()
    command = ""
    while command.lower() != "exit" and command.lower() != "quit":  # We keep asking the user for input until they tell us to quit.
        try:    # We have a Try loop for any potential crashes
            command = input("\n>> ")    # Here we get a command from the user to see what they want to do.
            if command.lower() == "help":
                helpMenu()
            elif command.lower() == "quit" or command.lower() == "exit":
                break
            elif "message " in command.lower():     # This is for our Message function
                if " encrypt" in command.lower():   # We then see if the user is going to encrypt or decrypt
                    message = input("\nMessage:\n")
                    if len(message)%2:              # If the message the user gives us has an odd number of characters,
                        message += " "              # the encrypter will iterate out of the string and crash the program.
                    print("\nEncryption:", encrypt(message), sep="\n")
                elif " decrypt" in command.lower():
                    message = input("\nMessage:\n")
                    print("\nDecryption:", decrypt(message), sep="\n")
                else:
                    synError(command)
            elif "calibrate " in command.lower():  # Here is our Calibration function which checks to see if the message will be preserved after encryption or decryption.
                if " encrypt" in command.lower():
                    message = input("\nMessage:\n")
                    if len(message)%2:
                        message += " "
                    print("\nEncryption:", encrypt(message), sep="\n")
                    print("\nDecryption:", decrypt(encrypt(message)), sep="\n")
                elif " decrypt" in command.lower():
                    message = input("\nMessage:\n")
                    print("\nDecryption:", decrypt(message), sep="\n")
                    print("\nEncryption:", encrypt(decrypt(message)), sep="\n")
                else:
                    synError(command)
            elif "file " in command.lower():        # This function takes the text stored in a file and either encrypts or decrypts it into another file.
                if " encrypt" in command.lower():
                    infile = input("Message filename: ")
                    outfile = input("Encryption filename: ")
                    with open(infile) as raw:
                        message = raw.read()
                    if len(message)%2:
                        message += " "
                    with open(outfile, "w", encoding="utf-8") as output:    # For unicode, we need to use a special encoder to write the text onto another file
                        output.write(encrypt(message))
                    print("Message successfully encrypted.")
                elif " decrypt" in command.lower():
                    infile = input("Message filename: ")
                    outfile = input("Decryption filename: ")
                    with open(infile, encoding=("utf-8")) as raw:           # And to read unicode from a file we need to use a special encoder.
                        message = raw.read()
                    with open(outfile, "w") as output:
                        output.write(decrypt(message))
                    print("Message successfully decrypted.")
                else:
                    synError(command)
            else:
                synError(command)                   # If the code passes through all the if statements, then it must not be syntactically correct.
        except KeyboardInterrupt:   #Now here I have a lot of error messages for possible errors that could happen especially with file handling.
            command = quitter()
        except FileNotFoundError:
            print(f"\"{infile}\" was not found in this directory.")
        except OSError:
            print(f"Either \"{infile}\" or \"{outfile}\" is not a proper filename.")
        except TypeError:
            print("Make sure to only encrypt ASCII characters.")
        except IndexError:
            print("Invalid Character in Message.")
        except UnicodeDecodeError:
            print("Make sure the file you're attempting to encrypt ONLY has ASCII characters.")


if __name__ == "__main__": 
    print("Caleb and Keith\'s Cipher:")
    main()