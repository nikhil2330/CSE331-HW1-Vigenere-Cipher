
def encrypt_vigenere():
    print("INPUT: ")
    plaintext = input()
    key = input()
    encrypted_text = ""
    full_key = ''
    c = 0
    for i in range(len(plaintext)):
        if not plaintext[i].isalpha():
            encrypted_text += plaintext[i]
        else:
            full_key += key[c % len(key)].upper()
            val = False
            if plaintext[i].islower():
                val = True
            letter = chr(((ord(plaintext[i].upper()) - 65 + ord(full_key[c]) - 65) % 26) + 65)
            c += 1
            if val:
                encrypted_text += letter.lower()
            else:
                encrypted_text += letter
    print(encrypted_text)


if __name__ == '__main__':
    encrypt_vigenere()
