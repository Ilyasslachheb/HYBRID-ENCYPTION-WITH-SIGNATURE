"""
SIGNATURE VERIFICATION MODULE
Handles digital signature creation and verification using RSA
"""

from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
from Crypto.PublicKey import RSA
import os


class SignatureHandler:
    """Handles RSA digital signatures for file verification"""
    
    def __init__(self):
        pass
    
    def sign_file(self, file_path, private_key_path, signature_output_path):
        """
        Create a digital signature for a file using RSA private key
        
        Args:
            file_path: Path to file to sign
            private_key_path: Path to RSA private key
            signature_output_path: Path where signature will be saved
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            print(f"\n[SIGNATURE] Creating signature for: {file_path}")
            
            # Step 1: Load RSA private key
            with open(private_key_path, 'rb') as f:
                private_key = RSA.import_key(f.read())
            print("  ✓ Loaded RSA private key")
            
            # Step 2: Read the file
            with open(file_path, 'rb') as f:
                file_data = f.read()
            print(f"  ✓ Loaded file ({len(file_data):,} bytes)")
            
            # Step 3: Create hash of file
            hash_obj = SHA256.new(file_data)
            print("  ✓ Created SHA-256 hash of file")
            
            # Step 4: Sign the hash with private key
            signature = pkcs1_15.new(private_key).sign(hash_obj)
            print("  ✓ Created RSA signature")
            
            # Step 5: Save signature to file
            with open(signature_output_path, 'wb') as f:
                f.write(signature)
            
            print(f"  ✓ Saved signature ({len(signature)} bytes)")
            print(f"[SIGNATURE] SUCCESS! Signature created: {signature_output_path}")
            
            return True
            
        except FileNotFoundError as e:
            print(f"[SIGNATURE] ERROR: File not found - {e}")
            return False
        except Exception as e:
            print(f"[SIGNATURE] ERROR: {e}")
            return False
    
    def verify_signature(self, file_path, signature_path, public_key_path):
        """
        Verify a file's digital signature using RSA public key
        
        Args:
            file_path: Path to file to verify
            signature_path: Path to signature file
            public_key_path: Path to RSA public key
            
        Returns:
            bool: True if signature is valid, False otherwise
        """
        try:
            print(f"\n[VERIFICATION] Verifying signature for: {file_path}")
            
            # Step 1: Load RSA public key
            with open(public_key_path, 'rb') as f:
                public_key = RSA.import_key(f.read())
            print("  ✓ Loaded RSA public key")
            
            # Step 2: Read the file
            with open(file_path, 'rb') as f:
                file_data = f.read()
            print(f"  ✓ Loaded file ({len(file_data):,} bytes)")
            
            # Step 3: Read the signature
            with open(signature_path, 'rb') as f:
                signature = f.read()
            print(f"  ✓ Loaded signature ({len(signature)} bytes)")
            
            # Step 4: Create hash of file
            hash_obj = SHA256.new(file_data)
            print("  ✓ Created SHA-256 hash of file")
            
            # Step 5: Verify signature
            try:
                pkcs1_15.new(public_key).verify(hash_obj, signature)
                print("  ✓ Signature is VALID")
                print("[VERIFICATION] SUCCESS! File signature verified - file is authentic and unmodified")
                return True
            except (ValueError, TypeError):
                print("  ✗ Signature is INVALID")
                print("[VERIFICATION] FAILED! File signature verification failed - file may be tampered with")
                return False
            
        except FileNotFoundError as e:
            print(f"[VERIFICATION] ERROR: File not found - {e}")
            return False
        except Exception as e:
            print(f"[VERIFICATION] ERROR: {e}")
            return False
    
    def sign_and_verify_demo(self, file_path, private_key_path, public_key_path):
        """
        Demo function that signs a file and immediately verifies it
        
        Args:
            file_path: Path to file
            private_key_path: Path to RSA private key
            public_key_path: Path to RSA public key
            
        Returns:
            bool: True if signature and verification successful
        """
        signature_path = file_path + '.sig'
        
        # Sign the file
        if not self.sign_file(file_path, private_key_path, signature_path):
            return False
        
        # Verify the signature
        if not self.verify_signature(file_path, signature_path, public_key_path):
            return False
        
        return True


# Module is ready for import
