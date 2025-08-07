def generate_key(plaintext, keyword):
    key = []
    keyword = keyword.upper()
    j = 0  # index for keyword

    for i in range(len(plaintext)):
        if plaintext[i].isalpha():
            key.append(keyword[j % len(keyword)])
            j += 1
        else:
            key.append(plaintext[i])  # preserve spaces/punctuation

    return ''.join(key)


def vigenere_encrypt(plaintext, keyword):
    plaintext = plaintext.upper()
    key = generate_key(plaintext, keyword)
    cipher_text = ""

    for p, k in zip(plaintext, key):
        if p.isalpha():
            enc_char = chr((ord(p) + ord(k) - 2 * ord('A')) % 26 + ord('A'))
            cipher_text += enc_char
        else:
            cipher_text += p  # preserve non-alphabetic characters

    return cipher_text


def vigenere_decrypt(cipher_text, keyword):
    cipher_text = cipher_text.upper()
    key = generate_key(cipher_text, keyword)
    original_text = ""

    for c, k in zip(cipher_text, key):
        if c.isalpha():
            dec_char = chr((ord(c) - ord(k) + 26) % 26 + ord('A'))
            original_text += dec_char
        else:
            original_text += c  # preserve non-alphabetic characters

    return original_text


# Example usage
if __name__ == "__main__":
    plaintext = input("Enter plaintext: ")
    keyword = input("Enter keyword: ")

    encrypted = vigenere_encrypt(plaintext, keyword)
    decrypted = vigenere_decrypt(encrypted, keyword)

    print("\nEncrypted text:", encrypted)
    print("Decrypted text:", decrypted)