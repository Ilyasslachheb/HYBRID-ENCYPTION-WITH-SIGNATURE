"""
MAIN COORDINATION MODULE
Provides user interface to choose and use different services:
1. Encrypt File
2. Decrypt File  
3. Sign File
4. Verify Signature
"""

import sys
import os

# Add current directory to path to ensure imports work
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

# Try to import modules
try:
    from encryption import FileEncryptor
    from decryption import FileDecryptor
    from signature_verify import SignatureHandler
except ImportError as e:
    print("\n" + "="*70)
    print("ERROR: Cannot import required modules!")
    print("="*70)
    print(f"\nError details: {e}")
    print("\nPlease make sure these files are in the same directory:")
    print("  - encryption.py")
    print("  - decryption.py")
    print("  - signature_verify.py")
    print("  - main.py (this file)")
    print("\nCurrent directory:", os.getcwd())
    print("\nFiles in current directory:")
    for f in os.listdir('.'):
        if f.endswith('.py'):
            print(f"  - {f}")
    print("="*70)
    sys.exit(1)


class HybridCryptoSystem:
    """Main coordinator for the hybrid encryption system"""
    
    def __init__(self):
        self.encryptor = FileEncryptor()
        self.decryptor = FileDecryptor()
        self.signature_handler = SignatureHandler()
    
    def display_menu(self):
        """Display the main menu"""
        print("\n" + "="*60)
        print("     HYBRID ENCRYPTION SYSTEM (AES-GCM + RSA)")
        print("="*60)
        print("\nAvailable Services:")
        print("  1. Encrypt File")
        print("  2. Decrypt File")
        print("  3. Sign File (Create Digital Signature)")
        print("  4. Verify Signature")
        print("  5. Exit")
        print("="*60)
    
    def get_user_choice(self):
        """Get user's menu choice"""
        while True:
            try:
                choice = input("\nEnter your choice (1-5): ").strip()
                if choice in ['1', '2', '3', '4', '5']:
                    return choice
                else:
                    print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")
            except KeyboardInterrupt:
                print("\n\nExiting...")
                return '5'
    
    def service_encrypt_file(self):
        """Service 1: Encrypt a file"""
        print("\n" + "="*60)
        print("SERVICE 1: FILE ENCRYPTION")
        print("="*60)
        
        # Get input file path
        input_file = input("\nEnter path to file to encrypt: ").strip()
        if not os.path.exists(input_file):
            print(f"ERROR: File '{input_file}' not found!")
            return
        
        # Get output file path
        default_output = input_file + ".enc"
        output_file = input(f"Enter output path (default: {default_output}): ").strip()
        if not output_file:
            output_file = default_output
        
        # Get public key path
        public_key = input("Enter path to RSA public key: ").strip()
        if not os.path.exists(public_key):
            print(f"ERROR: Public key '{public_key}' not found!")
            return
        
        # Perform encryption
        success = self.encryptor.encrypt_file(input_file, output_file, public_key)
        
        if success:
            print("\n" + "="*60)
            print("ENCRYPTION COMPLETED SUCCESSFULLY!")
            print(f"Encrypted file saved at: {output_file}")
            print("="*60)
        else:
            print("\n" + "="*60)
            print("ENCRYPTION FAILED!")
            print("="*60)
    
    def service_decrypt_file(self):
        """Service 2: Decrypt a file"""
        print("\n" + "="*60)
        print("SERVICE 2: FILE DECRYPTION")
        print("="*60)
        
        # Get encrypted file path
        input_file = input("\nEnter path to encrypted file: ").strip()
        if not os.path.exists(input_file):
            print(f"ERROR: File '{input_file}' not found!")
            return
        
        # Verify it's an encrypted file
        if not self.decryptor.verify_encrypted_file(input_file):
            print("ERROR: This doesn't appear to be a valid encrypted file!")
            return
        
        # Get output file path
        default_output = input_file.replace('.enc', '_decrypted')
        if default_output == input_file:
            default_output = input_file + "_decrypted"
        
        output_file = input(f"Enter output path (default: {default_output}): ").strip()
        if not output_file:
            output_file = default_output
        
        # Get private key path
        private_key = input("Enter path to RSA private key: ").strip()
        if not os.path.exists(private_key):
            print(f"ERROR: Private key '{private_key}' not found!")
            return
        
        # Perform decryption
        success = self.decryptor.decrypt_file(input_file, output_file, private_key)
        
        if success:
            print("\n" + "="*60)
            print("DECRYPTION COMPLETED SUCCESSFULLY!")
            print(f"Decrypted file saved at: {output_file}")
            print("="*60)
        else:
            print("\n" + "="*60)
            print("DECRYPTION FAILED!")
            print("="*60)
    
    def service_sign_file(self):
        """Service 3: Create digital signature for a file"""
        print("\n" + "="*60)
        print("SERVICE 3: CREATE DIGITAL SIGNATURE")
        print("="*60)
        
        # Get file path
        file_path = input("\nEnter path to file to sign: ").strip()
        if not os.path.exists(file_path):
            print(f"ERROR: File '{file_path}' not found!")
            return
        
        # Get signature output path
        default_sig = file_path + ".sig"
        signature_path = input(f"Enter signature output path (default: {default_sig}): ").strip()
        if not signature_path:
            signature_path = default_sig
        
        # Get private key path
        private_key = input("Enter path to RSA private key: ").strip()
        if not os.path.exists(private_key):
            print(f"ERROR: Private key '{private_key}' not found!")
            return
        
        # Create signature
        success = self.signature_handler.sign_file(file_path, private_key, signature_path)
        
        if success:
            print("\n" + "="*60)
            print("SIGNATURE CREATED SUCCESSFULLY!")
            print(f"Signature saved at: {signature_path}")
            print("="*60)
        else:
            print("\n" + "="*60)
            print("SIGNATURE CREATION FAILED!")
            print("="*60)
    
    def service_verify_signature(self):
        """Service 4: Verify a file's digital signature"""
        print("\n" + "="*60)
        print("SERVICE 4: VERIFY DIGITAL SIGNATURE")
        print("="*60)
        
        # Get file path
        file_path = input("\nEnter path to file to verify: ").strip()
        if not os.path.exists(file_path):
            print(f"ERROR: File '{file_path}' not found!")
            return
        
        # Get signature path
        default_sig = file_path + ".sig"
        signature_path = input(f"Enter signature file path (default: {default_sig}): ").strip()
        if not signature_path:
            signature_path = default_sig
        
        if not os.path.exists(signature_path):
            print(f"ERROR: Signature file '{signature_path}' not found!")
            return
        
        # Get public key path
        public_key = input("Enter path to RSA public key: ").strip()
        if not os.path.exists(public_key):
            print(f"ERROR: Public key '{public_key}' not found!")
            return
        
        # Verify signature
        success = self.signature_handler.verify_signature(file_path, signature_path, public_key)
        
        if success:
            print("\n" + "="*60)
            print("✓ SIGNATURE VALID - FILE IS AUTHENTIC!")
            print("="*60)
        else:
            print("\n" + "="*60)
            print("✗ SIGNATURE INVALID - FILE MAY BE TAMPERED!")
            print("="*60)
    
    def run(self):
        """Main loop for the application"""
        print("\n")
        print("*"*60)
        print("  WELCOME TO HYBRID ENCRYPTION SYSTEM")
        print("  AES-GCM (Fast File Encryption) + RSA (Secure Key Exchange)")
        print("*"*60)
        
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == '1':
                self.service_encrypt_file()
            elif choice == '2':
                self.service_decrypt_file()
            elif choice == '3':
                self.service_sign_file()
            elif choice == '4':
                self.service_verify_signature()
            elif choice == '5':
                print("\n" + "="*60)
                print("Thank you for using Hybrid Encryption System!")
                print("="*60)
                break
            
            input("\nPress Enter to continue...")


def main():
    """Entry point for the application"""
    system = HybridCryptoSystem()
    system.run()


if __name__ == "__main__":
    main()
