from helper import crack_vigenere_with_key_length_helper, get_key, decrypt_vigenere, crack_vigenere_with_key_length_helper_up


def crack_vigenere_with_key_length(ciphertext=None, key_length=None, key_length_list=None):
    if ciphertext is None:
        print("INPUT: ")
        ciphertext = input()
        print()
    code_ciphertext = ciphertext.upper().replace(" ", "")
    valid = False

    if key_length_list is not None:
        for key_length in key_length_list:
            if crack_vigenere_with_key_length_helper_up(ciphertext, code_ciphertext, key_length):
                valid = True
                break
        if not valid:
            for key_length in key_length_list:
                key_length = int(key_length)
                if crack_vigenere_with_key_length_helper(ciphertext, code_ciphertext, key_length):
                    valid = True
                    break

        if not valid:
            key = get_key(code_ciphertext, key_length_list[0])
            print()
            print(str(key))
            decrypt_vigenere(True, ciphertext, key)
    else:
        if key_length is None:
            key_length = input()
            while not key_length.isnumeric():
                key_length = input()
        key_length = int(key_length)
        if crack_vigenere_with_key_length_helper(ciphertext, code_ciphertext, key_length):
            valid = True
        if not valid:
            key = get_key(code_ciphertext, key_length)
            print()
            print(str(key))
            decrypt_vigenere(True, ciphertext, key)


if __name__ == '__main__':
    crack_vigenere_with_key_length()
