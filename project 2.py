# Basic Encryption & Decryption (Caesar Cipher)

text = input("Enter your text: ")
shift = int(input("Enter shift key: "))

encrypted = ""

# Encryption
for ch in text:
    if ch.isalpha():
        if ch.islower():
            encrypted += chr((ord(ch) - ord('a') + shift) % 26 + ord('a'))
        else:
            encrypted += chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))
    else:
        encrypted += ch

print("\nEncrypted Text:", encrypted)

# Decryption
decrypted = ""

for ch in encrypted:
    if ch.isalpha():
        if ch.islower():
            decrypted += chr((ord(ch) - ord('a') - shift) % 26 + ord('a'))
        else:
            decrypted += chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
    else:
        decrypted += ch

print("Decrypted Text:", decrypted)