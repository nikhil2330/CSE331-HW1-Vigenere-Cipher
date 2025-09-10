def decrypt_vigenere(output, ciphertext=None, key=None):
    if ciphertext is None:
        print("INPUT: ")
        ciphertext = input()
    if key is None:
        key = input()
    decrypted_text = ""
    full_key = ''
    c = 0
    for i in range(len(ciphertext)):
        if not ciphertext[i].isalpha():
            decrypted_text += ciphertext[i]
        else:
            full_key += key[c % len(key)].upper()
            val = 0
            if ord(ciphertext[i]) in range(97, 123):
                val = 1
            letter = chr(((ord(ciphertext[i].upper()) - 65 - ord(full_key[c]) - 65) % 26) + 65)
            c += 1
            if val == 1:
                decrypted_text += letter.lower()
            else:
                decrypted_text += letter
    if output:
        print(decrypted_text)
    return decrypted_text


if __name__ == '__main__':
    decrypt_vigenere(output=True)
