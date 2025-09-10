from helper import calc_ioc, convert_cipher
import string
from task3 import crack_vigenere_with_key_length


def complete_crack_vigenere(accuracy=None):
    print("INPUT: ")
    ciphertext = input()
    code_ciphertext_no_punc = ''.join([i for i in ciphertext if i not in string.punctuation]).upper().replace(" ", "")
    code_ciphertext = ciphertext.upper().replace(" ", "")
    ioc_english = 0.0686
    key_length = 2
    rg = 30 if len(code_ciphertext_no_punc) >= 30 else len(code_ciphertext_no_punc)

    ioc_s = [0 for _ in range(rg)]
    x = 0
    while key_length < len(ioc_s):
        avg_ioc = 0
        key_texts = convert_cipher(code_ciphertext, key_length)
        for key_text in key_texts:
            avg_ioc += calc_ioc(key_text)
        ioc_s[x] = avg_ioc / len(key_texts)
        key_length += 1
        x += 1

    def closest(n):
        return abs(n - ioc_english)

    sorted_ioc_s = ioc_s.copy()
    sorted_ioc_s.sort(key=closest)
    key_length = ioc_s.index(sorted_ioc_s[0]) + 2
    if accuracy is not None:
        suitable_key_lengths = [ioc_s.index(sorted_ioc_s[i]) + 2 for i in range(accuracy)]
    else:
        suitable_key_lengths = [ioc_s.index(sorted_ioc_s[i]) + 2 for i in range(5)]
    crack_vigenere_with_key_length(ciphertext, key_length, suitable_key_lengths)


if __name__ == '__main__':
    complete_crack_vigenere(15)
