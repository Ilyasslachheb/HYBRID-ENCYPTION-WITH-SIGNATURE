ready to copy and paste directly into README.md:

# Hybrid Encryption Project (AES-GCM + RSA)

## Description
This project implements a hybrid encryption system using AES-256 in GCM mode for fast and secure file encryption, and RSA-2048 for secure key exchange. It also supports digital signatures using RSA and SHA-2 hashing to ensure file integrity. A Graphical User Interface (GUI) is provided to make encryption, decryption, signing, and signature verification accessible to both technical and non-technical users.

## Requirements
- Python 3.x
- Python Libraries:
  - `pycryptodome` → Cryptography library
  - `tkinter` → GUI library (usually included with Python)

Install the required library via pip:

```bash
pip install pycryptodome


tkinter is usually included with Python. If not, install it according to your OS.

Getting Started
1. Generate RSA Keys

Before encrypting any files, you must generate a RSA key pair:

python keygen.py


This will generate:

private_key.pem → Keep it secret

public_key.pem → Can be shared to encrypt files

2. Run the GUI

Launch the ui:

python gui_fixed.py


Use the GUI to:

Encrypt files (.enc output)

Decrypt files

Sign files (.sig output)

Verify file signatures

All outputs are saved in the location you specify during the process.

How It Works

Encryption

AES-256 GCM encrypts the file content.

The AES key is encrypted using RSA-2048 for secure sharing.

The encrypted file contains both the ciphertext and authentication tag.

Decryption

The AES key is recovered using the RSA private key.

AES decrypts the file content and verifies integrity using the tag.

Signing

SHA-2 hash of the file is generated.

Hash is encrypted with the RSA private key to create a signature (.sig).

Signature Verification

The file is hashed with SHA-2.

Signature is decrypted with the RSA public key.

If the hashes match, the file is verified as authentic.

Notes

Never share your private key (.pem).

Only share encrypted files (.enc) and signatures (.sig).

Ensure that files are not too large to avoid memory issues.

Always run keygen.py first to create RSA keys before using encryption or signing features.

Project Structure
HybridEncryptionProject/
├─ main.py
├─ encryption.py
├─ decryption.py
├─ signature_verify.py
├─ keygen.py
├─ README.md
├─ .gitignore
└─ ... (other supporting files)

Author

ilyass lachheb