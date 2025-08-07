import string

def generate_cipher_alphabet(keyword):
    # Remove duplicates while preserving order
    keyword = "".join(sorted(set(keyword), key=keyword.index))
    keyword = keyword.upper()

    # Full alphabet
    alphabet = string.ascii_uppercase

    # Remaining letters (excluding those in the keyword)
    remaining_letters = "".join([ch for ch in alphabet if ch not in keyword])

    # Construct final cipher alphabet
    cipher_alphabet = keyword + remaining_letters
    return dict(zip(alphabet, cipher_alphabet))


def keyword_encrypt(plaintext, keyword):
    cipher_map = generate_cipher_alphabet(keyword)
    result = ""

    for ch in plaintext:
        if ch.isupper():
            result += cipher_map.get(ch, ch)
        elif ch.islower():
            result += cipher_map.get(ch.upper(), ch).lower()
        else:
            result += ch  # Keep punctuation/space unchanged

    return result


# Example usage
if __name__ == "__main__":
    plaintext = input("Enter plaintext: ")
    keyword = input("Enter keyword: ")

    encrypted = keyword_encrypt(plaintext, keyword)
    print("\nEncrypted text:", encrypted)