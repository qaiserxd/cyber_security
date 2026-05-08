def encrypt(text, key):
    result = []
    key = key.upper()
    key_index = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 65
            if char.isupper():
                result.append(chr((ord(char) + shift - 65) % 26 + 65))
            else:
                result.append(chr((ord(char) + shift - 97) % 26 + 97))
            key_index += 1
        else:
            result.append(char)

    return "".join(result)


def decrypt(text, key):
    result = []
    key = key.upper()
    key_index = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 65
            if char.isupper():
                result.append(chr((ord(char) - shift - 65) % 26 + 65))
            else:
                result.append(chr((ord(char) - shift - 97) % 26 + 97))
            key_index += 1
        else:
            result.append(char)

    return "".join(result)


def cryptanalysis(text, keys_list):
    print("\n--- Cryptanalysis Results ---")
    for k in keys_list:
        possible_text = decrypt(text, k)
        print(f"Trying key '{k}': {possible_text}")


plain_text = "APPLE"
keyword = "SNOW"
keys = ["HELLO", "WORLD", "SKY", "KEY", "SNOW"]

encrypted = encrypt(plain_text, keyword)
decrypted = decrypt(encrypted, keyword)

print(f"Original Text: {plain_text}")
print(f"Keyword      : {keyword}")
print(f"Encrypted    : {encrypted}")
print(f"Decrypted    : {decrypted}")

cryptanalysis(encrypted, keys)
