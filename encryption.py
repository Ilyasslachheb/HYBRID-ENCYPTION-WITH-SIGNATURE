"""
ENCRYPTION MODULE
Handles file encryption using AES-GCM and RSA hybrid encryption
"""

from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.Random import get_random_bytes
from Crypto.PublicKey import RSA
import os


class FileEncryptor:
    """Handles encryption of files using AES-GCM and RSA"""
    
    def __init__(self):
        self.aes_key_size = 32  # 256-bit AES key
    
    def encrypt_file(self, input_file_path, output_file_path, public_key_path):
        """
        Encrypt a file using AES-GCM (for data) and RSA (for key)
        
        Args:
            input_file_path: Path to file to encrypt
            output_file_path: Path where encrypted file will be saved
            public_key_path: Path to RSA public key file
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            print(f"\n[ENCRYPTION] Starting encryption of: {input_file_path}")
            
            # Step 1: Load RSA public key
            with open(public_key_path, 'rb') as f:
                public_key = RSA.import_key(f.read())
            print("  ✓ Loaded RSA public key")
            
            # Step 2: Read the file to encrypt
            with open(input_file_path, 'rb') as f:
                file_data = f.read()
            file_size = len(file_data)
            print(f"  ✓ Loaded file ({file_size:,} bytes)")
            
            # Step 3: Generate random AES key
            aes_key = get_random_bytes(self.aes_key_size)
            print("  ✓ Generated AES-256 key")
            
            # Step 4: Encrypt file data with AES-GCM
            cipher_aes = AES.new(aes_key, AES.MODE_GCM)
            ciphertext, tag = cipher_aes.encrypt_and_digest(file_data)
            print("  ✓ Encrypted file data with AES-GCM")
            
            # Step 5: Encrypt AES key with RSA public key
            cipher_rsa = PKCS1_OAEP.new(public_key)
            encrypted_aes_key = cipher_rsa.encrypt(aes_key)
            print("  ✓ Encrypted AES key with RSA")
            
            # Step 6: Save encrypted file with all components
            with open(output_file_path, 'wb') as f:
                # Write magic header
                f.write(b'HYBENC01')  # 8 bytes header
                
                # Write encrypted AES key
                f.write(len(encrypted_aes_key).to_bytes(4, 'big'))
                f.write(encrypted_aes_key)
                
                # Write nonce
                f.write(len(cipher_aes.nonce).to_bytes(4, 'big'))
                f.write(cipher_aes.nonce)
                
                # Write authentication tag
                f.write(len(tag).to_bytes(4, 'big'))
                f.write(tag)
                
                # Write encrypted data
                f.write(ciphertext)
            
            encrypted_size = os.path.getsize(output_file_path)
            print(f"  ✓ Saved encrypted file ({encrypted_size:,} bytes)")
            print(f"[ENCRYPTION] SUCCESS! File encrypted: {output_file_path}")
            
            return True
            
        except FileNotFoundError as e:
            print(f"[ENCRYPTION] ERROR: File not found - {e}")
            return False
        except Exception as e:
            print(f"[ENCRYPTION] ERROR: {e}")
            return False
    
    def get_encryption_info(self, encrypted_file_path):
        """
        Get information about an encrypted file
        
        Args:
            encrypted_file_path: Path to encrypted file
            
        Returns:
            dict: Information about the encrypted file
        """
        try:
            file_size = os.path.getsize(encrypted_file_path)
            
            with open(encrypted_file_path, 'rb') as f:
                header = f.read(8)
                if header != b'HYBENC01':
                    return None
                
                # Read key size
                key_len = int.from_bytes(f.read(4), 'big')
                
            return {
                'file_path': encrypted_file_path,
                'file_size': file_size,
                'is_valid': True,
                'format': 'Hybrid Encryption (AES-GCM + RSA)'
            }
            
        except Exception as e:
            return None


# Module is ready for import
