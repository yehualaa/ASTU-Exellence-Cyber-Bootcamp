Single-Byte XOR Decryption Tool

A simple Python command-line tool built to decrypt hexadecimal messages encrypted with a single-byte XOR key. This project was created for the Mission 04 cryptography assignment.

How It Works

Single-byte XOR encryption takes each byte of a message and combines it with a single key (a number between 0 and 255) using the XOR bitwise operation. Because XOR is reversible, applying the exact same key to the encrypted bytes restores the original message.
This script:
1. Asks you for the single-byte XOR key (in decimal like 42 or hex like 0x2a).
2. Asks you for the encrypted ciphertext in hexadecimal format.
3. Converts the hex string into raw bytes, XORs each byte with your key, and prints the readable plaintext.

Requirements

• Python 3.x (Uses built-in Python libraries only—no extra packages required).

How to Run

1. Open your terminal and navigate to the project folder.
2. Run the script:bash
python3 xor_decrypt.py
Use code with caution.

Example Usage & Output


Example 1: Mission 04 Challenge

text
Enter XOR key: 42
Enter ciphertext (HEX): 4b595e5f6f695152455875444f4f4e59754b75414f5357

Decrypted message: astuEC{xor_needs_a_key}
Use code with caution.

Example 2: Custom Test Message

text
Enter XOR key: 15
Enter ciphertext (HEX): 476a636360

Decrypted message: Hello
Use code with caution.

Screenshot


Project Structure

Show Code
Download diagram SVG
