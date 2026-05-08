def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) + shift - 65) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) + shift - 97) % 26 + 97)
        else:
            result += char
    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


plain_text = "Hello World!"
shift_amount = 4

encrypted = encrypt(plain_text, shift_amount)
decrypted = decrypt(encrypted, shift_amount)

print(f"Original Text: {plain_text}")
print(f"Shift Amount : {shift_amount}")
print(f"Encrypted    : {encrypted}")
print(f"Decrypted    : {decrypted}")
