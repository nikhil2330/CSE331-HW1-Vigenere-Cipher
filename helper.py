# requirements: pyspellchecker

import collections
from spellchecker import SpellChecker
import string

from task2 import decrypt_vigenere

letter_frequency = (
    0.082, 0.015, 0.028, 0.043, 0.127, 0.022, 0.020, 0.061, 0.070, 0.0015, 0.0077, 0.040, 0.024, 0.067, 0.075, 0.019,
    0.00095, 0.060, 0.063, 0.091, 0.028, 0.0098, 0.024, 0.0015, 0.020, 0.00074)


def longest_word(text):
    textlist = text.split(" ")
    return max(textlist, key=len)


def get_words(text, word, key_length):
    textlist = text.split()
    words = [word]
    length = len(word)
    left = textlist.index(word) - 1
    right = textlist.index(word) + 1
    while length < key_length and (left >= 0 or right < len(textlist)):
        if left >= 0:
            words.insert(0, textlist[left])
            length += len(textlist[left])
            left -= 1
        if length >= key_length:
            break
        if right < len(textlist):
            words.append(textlist[right])
            length += len(textlist[right])
            right += 1
    return words


def convert_cipher(ciphertext, key_length):
    key_texts = ['' for _ in range(key_length)]
    c = 0
    for i in range(len(ciphertext)):
        if ciphertext[i].isalpha():
            key_texts[c % key_length] += ciphertext[i]
            c += 1
    return key_texts


def get_key(ciphertext, key_length):
    key = ''
    letters = [chr(i) for i in range(65, 91)]
    key_texts = convert_cipher(ciphertext, key_length)
    for key_text in key_texts:
        current_freq = collections.deque(0 for _ in range(26))
        for i in key_text:
            current_freq[ord(i) - 65] += 1 / (len(key_text))
        values = [0 for _ in range(26)]
        shift = 0
        for i in range(len(letter_frequency)):
            value = sum([(letter_frequency[j] * current_freq[j]) for j in range(len(letter_frequency))])
            values[i] = value
            current_freq.rotate(-1)
            shift = values.index(max(values))
        key += letters[shift]
    key = shorten_key(key)
    return key


def shorten_key(key):
    for i in range(1, (len(key) // 2) + 1):
        if len(key) % i == 0:
            if key[:i] * (len(key) // i) == key:
                key = key[:i]
    return key


def get_valid_words_count(words):
    words = words.split()
    s = SpellChecker()
    count = 0
    for i in words:
        if i in s:
            count += 1
    return count / len(words)


def crack_vigenere_with_key_length_helper_up(ciphertext, code_ciphertext, key_length):
    key = get_key(code_ciphertext, key_length)
    decrypted_text = decrypt_vigenere(False, ciphertext, key).upper().replace("-", " ")
    decrypted_text_no_punc = ''.join([i for i in decrypted_text if i not in string.punctuation])
    if get_valid_words_count(decrypted_text_no_punc) < 0.82:
        return False
    else:
        print()
        print(str(key))
        decrypt_vigenere(True, ciphertext, key)
        return True


def crack_vigenere_with_key_length_helper(ciphertext, code_ciphertext, key_length):
    s = SpellChecker()
    key = get_key(code_ciphertext, key_length)
    decrypted_text = decrypt_vigenere(False, ciphertext, key).upper().replace("-", " ")
    decrypted_text_no_punc = ''.join([i for i in decrypted_text if i not in string.punctuation])
    word = longest_word(decrypted_text_no_punc)
    words = get_words(decrypted_text_no_punc, word, key_length)
    decrypted_text_alpha = ''.join(
        [decrypted_text[i] for i in range(len(decrypted_text)) if decrypted_text[i].isalpha()])
    if s[str(word)]:
        print()
        print(str(key))
        decrypt_vigenere(True, ciphertext, key)
        return True
    else:
        suggestions = s.candidates(str(word))

        if suggestions:
            suggestions = [suggestion.upper() for suggestion in suggestions if
                           len(suggestion) == len(word)]
        if suggestions:
            for suggestion in suggestions:
                word_pos = decrypted_text_alpha.find(str(word))
                key_pos_for_word = word_pos % key_length
                shifts = [((ord(word[i]) - ord(suggestion[i])) % 26) for i in range(len(suggestion))]
                new_key = list(key)
                shifted = []
                for i in range(len(shifts)):
                    key_i = (key_pos_for_word + i) % key_length
                    if key_i not in shifted:
                        letter = new_key[key_i]
                        new_key[key_i] = chr((ord(letter) - 65 + shifts[i]) % 26 + 65)
                        shifted.append(key_i)
                key = "".join(new_key)
                key = shorten_key(key)
                decrypted_text = decrypt_vigenere(False, ciphertext, key).upper().replace("-", " ")
                decrypted_text_no_punc = ''.join([i for i in decrypted_text if i not in string.punctuation])
                word = longest_word(decrypted_text_no_punc)
                word2 = longest_word(decrypted_text_no_punc.replace(str(word), ""))
                decrypted_text_alpha = ''.join(
                    [decrypted_text[i] for i in range(len(decrypted_text)) if decrypted_text[i].isalpha()])
                if get_valid_words_count(decrypted_text_no_punc) < 0.82:
                    break
            print()
            print(str(key))
            decrypt_vigenere(True, ciphertext, key)
            return True
    return False


def calc_ioc(text):
    n = len(text)
    current_freq = [0 for _ in range(26)]
    for i in text:
        current_freq[ord(i) - 65] += 1
    d = 1 if n == 1 else (n * (n - 1))
    ioc = (sum(f * (f - 1) for f in current_freq)) / d
    return ioc
