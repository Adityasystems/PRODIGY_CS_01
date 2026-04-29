def caesar_encrypt(text, shift):
    result = ""

    for char in text:
        # Encrypt uppercase letters
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)

        # Encrypt lowercase letters
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)

        # Leave other characters unchanged
        else:
            result += char

    return result


def caesar_decrypt(text, shift):
    # Decryption 
    return caesar_encrypt(text, -shift)


# Main Program
message = input("Enter the message: ")
shift = int(input("Enter the shift value: "))

encrypted_text = caesar_encrypt(message, shift)
print("\nEncrypted Message:", encrypted_text)

decrypted_text = caesar_decrypt(encrypted_text, shift)
print("Decrypted Message:", decrypted_text)
