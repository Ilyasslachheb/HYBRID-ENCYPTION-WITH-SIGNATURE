"""
DECRYPTION MODULE
Handles file decryption using AES-GCM and RSA hybrid encryption
"""

from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
import os


class FileDecryptor:
    """Handles decryption of files using AES-GCM and RSA"""
    
    def __init__(self):
        pass
    
    def decrypt_file(self, input_file_path, output_file_path, private_key_path):
        """
        Decrypt a file that was encrypted with AES-GCM and RSA
        
        Args:
            input_file_path: Path to encrypted file
            output_file_path: Path where decrypted file will be saved
            private_key_path: Path to RSA private key file
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            print(f"\n[DECRYPTION] Starting decryption of: {input_file_path}")
            
            # Step 1: Load RSA private key
            with open(private_key_path, 'rb') as f:
                private_key = RSA.import_key(f.read())
            print("  ✓ Loaded RSA private key")
            
            # Step 2: Read encrypted file
            with open(input_file_path, 'rb') as f:
                # Read and verify header
                header = f.read(8)
                if header != b'HYBENC01':
                    print("[DECRYPTION] ERROR: Invalid file format")
                    return False
                
                # Read encrypted AES key
                key_len = int.from_bytes(f.read(4), 'big')
                encrypted_aes_key = f.read(key_len)
                
                # Read nonce
                nonce_len = int.from_bytes(f.read(4), 'big')
                nonce = f.read(nonce_len)
                
                # Read authentication tag
                tag_len = int.from_bytes(f.read(4), 'big')
                tag = f.read(tag_len)
                
                # Read ciphertext (rest of file)
                ciphertext = f.read()
            
            print(f"  ✓ Loaded encrypted file ({len(ciphertext):,} bytes encrypted data)")
            
            # Step 3: Decrypt AES key with RSA private key
            cipher_rsa = PKCS1_OAEP.new(private_key)
            aes_key = cipher_rsa.decrypt(encrypted_aes_key)
            print("  ✓ Decrypted AES key with RSA")
            
            # Step 4: Decrypt file data with AES-GCM
            cipher_aes = AES.new(aes_key, AES.MODE_GCM, nonce=nonce)
            try:
                plaintext = cipher_aes.decrypt_and_verify(ciphertext, tag)
                print("  ✓ Decrypted file data with AES-GCM")
                print("  ✓ Authentication tag verified (file is authentic)")
            except ValueError:
                print("[DECRYPTION] ERROR: Authentication failed! File may have been tampered with.")
                return False
            
            # Step 5: Save decrypted file
            with open(output_file_path, 'wb') as f:
                f.write(plaintext)
            
            decrypted_size = len(plaintext)
            print(f"  ✓ Saved decrypted file ({decrypted_size:,} bytes)")
            print(f"[DECRYPTION] SUCCESS! File decrypted: {output_file_path}")
            
            return True
            
        except FileNotFoundError as e:
            print(f"[DECRYPTION] ERROR: File not found - {e}")
            return False
        except Exception as e:
            print(f"[DECRYPTION] ERROR: {e}")
            return False
    
    def verify_encrypted_file(self, encrypted_file_path):
        """
        Verify if a file is a valid encrypted file
        
        Args:
            encrypted_file_path: Path to encrypted file
            
        Returns:
            bool: True if valid encrypted file format
        """
        try:
            with open(encrypted_file_path, 'rb') as f:
                header = f.read(8)
                return header == b'HYBENC01'
        except:
            return False


# Module is ready for import
