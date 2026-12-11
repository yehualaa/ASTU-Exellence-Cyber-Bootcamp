# xor_decrypt.py
# Single-Byte XOR Decryption Tool

def xor_decrypt(hex_ciphertext: str, key: int) -> str:
    # Remove any spaces or line breaks from the hex input
    clean_hex = "".join(hex_ciphertext.split())
    
    # Convert the hexadecimal string into raw bytes
    cipher_bytes = bytes.fromhex(clean_hex)
    
    # Apply the XOR operation (^) to each byte using the single-byte key
    decrypted_bytes = bytes(byte ^ key for byte in cipher_bytes)
    
    # Decode the resulting bytes back into a readable UTF-8/ASCII string
    return decrypted_bytes.decode("utf-8", errors="replace")


def main():
    # Prompt the user for the single-byte XOR key (supports decimal like 42 or hex like 0x2a)
    key_input = input("Enter XOR key: ").strip()
    key = int(key_input, 0)  # Base 0 automatically detects decimal or 0x hex format

    # Validate that the key fits within a single byte (0 to 255)
    if not (0 <= key <= 255):
        print("Error: Single-byte XOR key must be between 0 and 255.")
        return

    # Prompt the user for the encrypted ciphertext in hexadecimal format
    hex_ciphertext = input("Enter ciphertext (HEX): ").strip()

    try:
        # Decrypt and display the original plaintext message
        plaintext = xor_decrypt(hex_ciphertext, key)
        print(f"\nDecrypted message: {plaintext}")
    except ValueError:
        print("\nError: Invalid hexadecimal input. Please check your ciphertext.")


if __name__ == "__main__":
    main()
