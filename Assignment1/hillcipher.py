import numpy as np

def get_key_matrix(n):
    print(f"Enter the {n}x{n} key matrix values (row-wise):")
    key_matrix = []
    for i in range(n):
        row = list(map(int, input().split()))
        while len(row) != n:
            print(f"Please enter exactly {n} integers for row {i + 1}:")
            row = list(map(int, input().split()))
        key_matrix.append(row)
    return np.array(key_matrix)

def process_plaintext(text, n):
    text = text.upper().replace("J", "I")
    text = ''.join(filter(str.isalpha, text))  # Keep only letters A-Z
    padding_length = (n - len(text) % n) % n
    text += 'X' * padding_length
    return text

def encrypt(text, key_matrix):
    cipher = ""
    n = key_matrix.shape[0]

    for i in range(0, len(text), n):
        block = [ord(char) - ord('A') for char in text[i:i+n]]
        block_vector = np.array(block)
        result_vector = np.dot(key_matrix, block_vector) % 26
        cipher += ''.join(chr(num + ord('A')) for num in result_vector)

    return cipher

def main():
    print("HILL CIPHER ALGORITHM")
    n = 2  # Fixed matrix size 2x2

    key_matrix = get_key_matrix(n)

    plaintext = input("Enter the Plaintext: ")
    plaintext = process_plaintext(plaintext, n)

    cipher_text = encrypt(plaintext, key_matrix)
    print("Cipher Text:", cipher_text)

if __name__ == "__main__":
    main()
