import os
from Crypto.PublicKey import RSA

def generate_keys():
    """Generate RSA key pair and save to files"""
    
    # Generate 2048-bit RSA key pair
    key = RSA.generate(2048)
    
    # Export private key in PEM format
    private_key = key.export_key()
    
    # Export public key in PEM format
    public_key = key.publickey().export_key()
    
    # Create folder for keys if it doesn't exist
    if not os.path.exists("./keys"):
        os.makedirs("./keys")
    
    private_path = "./keys/private.pem"
    public_path = "./keys/public.pem"
    
    # Save private key
    with open(private_path, "wb") as f:
        f.write(private_key)
    
    # Save public key
    with open(public_path, "wb") as f:
        f.write(public_key)
    
    print("✓ RSA key pair generated successfully!")
    print(f"✓ Private key saved to: {private_path}")
    print(f"✓ Public key saved to: {public_path}")
    
    return private_key, public_key

if __name__ == "__main__":
    generate_keys()