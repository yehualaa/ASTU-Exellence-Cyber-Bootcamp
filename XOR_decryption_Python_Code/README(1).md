# Single-Byte XOR Decryption Tool (`xor_decrypt.py`)

A simple, interactive Python command-line tool built to decrypt hexadecimal messages encrypted with a single-byte XOR key. This tool was developed and tested on Kali Linux as part of the **Mission 04 – XOR: The Missing Key** cryptography assignment.

## How It Works

Single-byte XOR encryption takes each byte of a plaintext message and combines it with a single 8-bit key (a value from `0` to `255`) using the XOR (`^`) bitwise operation. Because XOR is reversible, applying the exact same key to the encrypted bytes restores the original message (`Plaintext = Ciphertext ^ Key`).

When you run `xor_decrypt.py`, the program:
1. Prompts you to enter the single-byte XOR key (supports decimal like `42` or hexadecimal like `0x2a`).
2. Prompts you to enter the encrypted ciphertext in hexadecimal format.
3. Converts the hex string into raw bytes, performs the XOR operation on each byte using your key, and prints the readable plaintext message.

## Requirements

* **Python 3.x** (Uses standard built-in Python libraries only—no third-party packages required).

## How to Run

1. Open your terminal and navigate to the project directory (`~/AEC Bootcamp/assignment/Cryptography`).
2. Run the script using Python 3:
   ```bash
   python3 xor_decrypt.py
   ```

## Usage & Test Examples

The tool was verified using two separate test cases:

### 1. Mission 04 Challenge Ciphertext
* **XOR Key:** `42` (`0x2a`)
* **Ciphertext (HEX):** `4b595e5f6f695152455875444f4f4e59754b75414f5357`
* **Decrypted Message:** `astuEC{xor_needs_a_key}`

### 2. Custom Verification Test
* **XOR Key:** `15`
* **Ciphertext (HEX):** `476a636360`
* **Decrypted Message:** `Hello`

```text
┌──(yohanan㉿Yohanan)-[~/AEC Bootcamp/assignment/Cryptography]
└─$ python3 xor_decrypt.py
Enter XOR key: 42
Enter ciphertext (HEX): 4b595e5f6f695152455875444f4f4e59754b75414f5357

Decrypted message: astuEC{xor_needs_a_key}

┌──(yohanan㉿Yohanan)-[~/AEC Bootcamp/assignment/Cryptography]
└─$ python3 xor_decrypt.py
Enter XOR key: 15
Enter ciphertext (HEX): 476a636360

Decrypted message: Hello
```

## Screenshot Proof
![Uploading image.png…]()


![https://github.com/yehualaa/ASTU-Exellence-Cyber-Bootcamp/blob/main/XOR_decryption_Python_Code/xor_decrypt_test.png?raw=true]

## Repository Structure

```text
├── xor_decrypt.py              # Main Python single-byte XOR decryption script
├── README.md                   # Project documentation and usage guide
└── images/
    └── xor_decrypt_test.png    # Screenshot of terminal test runs
```
