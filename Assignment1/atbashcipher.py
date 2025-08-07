def atbash_cipher(text):
    result = ""
    for ch in text:
        if ch.isupper():
            mirrored = chr(ord('A') + (ord('Z') - ord(ch)))
        elif ch.islower():
            mirrored = chr(ord('a') + (ord('z') - ord(ch)))
        else:
            mirrored = ch  # Keep punctuation/space unchanged
        result += mirrored
    return result

# Example usage
if __name__ == "__main__":
    input_text = input("Enter text to encode using Atbash cipher: ")
    encrypted = atbash_cipher(input_text)
    print("Cipher Text:", encrypted)