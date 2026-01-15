"""
GUI APPLICATION FOR HYBRID ENCRYPTION SYSTEM - FIXED VERSION
Beautiful user interface with file upload/download capabilities
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import sys
import os
from pathlib import Path

# Add current directory to path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

# Import encryption modules
try:
    from encryption import FileEncryptor
    from decryption import FileDecryptor
    from signature_verify import SignatureHandler
except ImportError as e:
    print(f"Error importing modules: {e}")
    print("Make sure encryption.py, decryption.py, and signature_verify.py are in the same directory!")


class HybridEncryptionGUI:
    """Main GUI Application"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Hybrid Encryption System - AES-GCM + RSA")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # Initialize encryption modules
        self.encryptor = FileEncryptor()
        self.decryptor = FileDecryptor()
        self.sig_handler = SignatureHandler()
        
        # Variables
        self.selected_file = tk.StringVar()
        self.output_file = tk.StringVar()
        self.key_file = tk.StringVar()
        self.signature_file = tk.StringVar()
        
        # Setup UI
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the user interface"""
        
        # Title Section
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=80)
        title_frame.pack(fill=tk.X, padx=0, pady=0)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="🔐 Hybrid Encryption System",
            font=("Arial", 24, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack(pady=20)
        
        subtitle_label = tk.Label(
            title_frame,
            text="AES-256-GCM + RSA-2048 | Secure File Encryption & Digital Signatures",
            font=("Arial", 10),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        subtitle_label.pack()
        
        # Main Container
        main_container = tk.Frame(self.root, bg="#ecf0f1")
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Left Panel - Service Selection
        left_panel = tk.Frame(main_container, bg="white", relief=tk.RAISED, bd=2)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10), pady=0)
        
        service_label = tk.Label(
            left_panel,
            text="Select Service",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        service_label.pack(pady=15, padx=15)
        
        # Service Buttons
        self.create_service_button(left_panel, "🔒 Encrypt File", self.show_encrypt_panel, "#27ae60")
        self.create_service_button(left_panel, "🔓 Decrypt File", self.show_decrypt_panel, "#3498db")
        self.create_service_button(left_panel, "✍️ Sign File", self.show_sign_panel, "#e67e22")
        self.create_service_button(left_panel, "✅ Verify Signature", self.show_verify_panel, "#9b59b6")
        
        # Right Panel - Working Area
        self.right_panel = tk.Frame(main_container, bg="white", relief=tk.RAISED, bd=2)
        self.right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=0)
        
        # Bottom Status Bar - CREATE IT BEFORE calling show_encrypt_panel
        self.status_bar = tk.Label(
            self.root,
            text="Ready",
            bg="#34495e",
            fg="white",
            font=("Arial", 9),
            anchor=tk.W,
            padx=10
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Show initial panel - NOW it's safe to call this
        self.show_encrypt_panel()
    
    def create_service_button(self, parent, text, command, color):
        """Create a styled service button"""
        btn = tk.Button(
            parent,
            text=text,
            font=("Arial", 12, "bold"),
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=command,
            pady=15
        )
        btn.pack(fill=tk.X, padx=15, pady=5)
        
        return btn
    
    def clear_right_panel(self):
        """Clear the right panel"""
        for widget in self.right_panel.winfo_children():
            widget.destroy()
    
    def show_encrypt_panel(self):
        """Show encryption panel"""
        self.clear_right_panel()
        self.update_status("Encryption Service Selected")
        
        # Title
        title = tk.Label(
            self.right_panel,
            text="🔒 File Encryption",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#27ae60"
        )
        title.pack(pady=20)
        
        # File selection
        self.create_file_selector(
            self.right_panel,
            "Select File to Encrypt:",
            self.selected_file,
            self.browse_input_file
        )
        
        # Key selection
        self.create_file_selector(
            self.right_panel,
            "Select RSA Public Key:",
            self.key_file,
            lambda: self.browse_key_file(self.key_file)
        )
        
        # Output file
        self.create_file_selector(
            self.right_panel,
            "Output Encrypted File:",
            self.output_file,
            self.browse_output_file
        )
        
        # Encrypt button
        encrypt_btn = tk.Button(
            self.right_panel,
            text="🔒 ENCRYPT FILE",
            font=("Arial", 14, "bold"),
            bg="#27ae60",
            fg="white",
            activebackground="#229954",
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.perform_encryption,
            pady=15,
            padx=30
        )
        encrypt_btn.pack(pady=20)
        
        # Log area
        self.create_log_area(self.right_panel)
    
    def show_decrypt_panel(self):
        """Show decryption panel"""
        self.clear_right_panel()
        self.update_status("Decryption Service Selected")
        
        # Title
        title = tk.Label(
            self.right_panel,
            text="🔓 File Decryption",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#3498db"
        )
        title.pack(pady=20)
        
        # File selection
        self.create_file_selector(
            self.right_panel,
            "Select Encrypted File:",
            self.selected_file,
            self.browse_encrypted_file
        )
        
        # Key selection
        self.create_file_selector(
            self.right_panel,
            "Select RSA Private Key:",
            self.key_file,
            lambda: self.browse_key_file(self.key_file)
        )
        
        # Output file
        self.create_file_selector(
            self.right_panel,
            "Output Decrypted File:",
            self.output_file,
            self.browse_output_file
        )
        
        # Decrypt button
        decrypt_btn = tk.Button(
            self.right_panel,
            text="🔓 DECRYPT FILE",
            font=("Arial", 14, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.perform_decryption,
            pady=15,
            padx=30
        )
        decrypt_btn.pack(pady=20)
        
        # Log area
        self.create_log_area(self.right_panel)
    
    def show_sign_panel(self):
        """Show signature creation panel"""
        self.clear_right_panel()
        self.update_status("Digital Signature Service Selected")
        
        # Title
        title = tk.Label(
            self.right_panel,
            text="✍️ Create Digital Signature",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#e67e22"
        )
        title.pack(pady=20)
        
        # File selection
        self.create_file_selector(
            self.right_panel,
            "Select File to Sign:",
            self.selected_file,
            self.browse_input_file
        )
        
        # Key selection
        self.create_file_selector(
            self.right_panel,
            "Select RSA Private Key:",
            self.key_file,
            lambda: self.browse_key_file(self.key_file)
        )
        
        # Signature output
        self.create_file_selector(
            self.right_panel,
            "Signature Output File:",
            self.signature_file,
            self.browse_signature_file
        )
        
        # Sign button
        sign_btn = tk.Button(
            self.right_panel,
            text="✍️ CREATE SIGNATURE",
            font=("Arial", 14, "bold"),
            bg="#e67e22",
            fg="white",
            activebackground="#d35400",
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.perform_signing,
            pady=15,
            padx=30
        )
        sign_btn.pack(pady=20)
        
        # Log area
        self.create_log_area(self.right_panel)
    
    def show_verify_panel(self):
        """Show signature verification panel"""
        self.clear_right_panel()
        self.update_status("Signature Verification Service Selected")
        
        # Title
        title = tk.Label(
            self.right_panel,
            text="✅ Verify Digital Signature",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#9b59b6"
        )
        title.pack(pady=20)
        
        # File selection
        self.create_file_selector(
            self.right_panel,
            "Select File to Verify:",
            self.selected_file,
            self.browse_input_file
        )
        
        # Signature file
        self.create_file_selector(
            self.right_panel,
            "Select Signature File:",
            self.signature_file,
            self.browse_signature_file
        )
        
        # Key selection
        self.create_file_selector(
            self.right_panel,
            "Select RSA Public Key:",
            self.key_file,
            lambda: self.browse_key_file(self.key_file)
        )
        
        # Verify button
        verify_btn = tk.Button(
            self.right_panel,
            text="✅ VERIFY SIGNATURE",
            font=("Arial", 14, "bold"),
            bg="#9b59b6",
            fg="white",
            activebackground="#8e44ad",
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.perform_verification,
            pady=15,
            padx=30
        )
        verify_btn.pack(pady=20)
        
        # Log area
        self.create_log_area(self.right_panel)
    
    def create_file_selector(self, parent, label_text, var, browse_command):
        """Create a file selector widget"""
        frame = tk.Frame(parent, bg="white")
        frame.pack(fill=tk.X, padx=20, pady=10)
        
        label = tk.Label(
            frame,
            text=label_text,
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        label.pack(anchor=tk.W, pady=(0, 5))
        
        input_frame = tk.Frame(frame, bg="white")
        input_frame.pack(fill=tk.X)
        
        entry = tk.Entry(
            input_frame,
            textvariable=var,
            font=("Arial", 10),
            relief=tk.SOLID,
            bd=1
        )
        entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=5)
        
        browse_btn = tk.Button(
            input_frame,
            text="Browse",
            font=("Arial", 9, "bold"),
            bg="#34495e",
            fg="white",
            activebackground="#2c3e50",
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=browse_command,
            padx=15,
            pady=5
        )
        browse_btn.pack(side=tk.LEFT, padx=(5, 0))
    
    def create_log_area(self, parent):
        """Create log/output area"""
        log_frame = tk.Frame(parent, bg="white")
        log_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        log_label = tk.Label(
            log_frame,
            text="Operation Log:",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        log_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            font=("Courier", 9),
            bg="#2c3e50",
            fg="#ecf0f1",
            relief=tk.SOLID,
            bd=1,
            height=10
        )
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # Clear log button
        clear_btn = tk.Button(
            log_frame,
            text="Clear Log",
            font=("Arial", 9),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.clear_log,
            pady=3
        )
        clear_btn.pack(pady=(5, 0))
    
    def log(self, message):
        """Add message to log"""
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.root.update()
    
    def clear_log(self):
        """Clear the log"""
        self.log_text.delete(1.0, tk.END)
    
    def update_status(self, message):
        """Update status bar"""
        self.status_bar.config(text=message)
        self.root.update()
    
    # File browsing methods
    def browse_input_file(self):
        """Browse for input file"""
        filename = filedialog.askopenfilename(
            title="Select File",
            filetypes=[("All Files", "*.*")]
        )
        if filename:
            self.selected_file.set(filename)
            # Auto-suggest output filename
            if not self.output_file.get():
                self.output_file.set(filename + ".enc")
    
    def browse_encrypted_file(self):
        """Browse for encrypted file"""
        filename = filedialog.askopenfilename(
            title="Select Encrypted File",
            filetypes=[("Encrypted Files", "*.enc"), ("All Files", "*.*")]
        )
        if filename:
            self.selected_file.set(filename)
            # Auto-suggest output filename
            if not self.output_file.get():
                if filename.endswith('.enc'):
                    self.output_file.set(filename[:-4])
                else:
                    self.output_file.set(filename + "_decrypted")
    
    def browse_output_file(self):
        """Browse for output file"""
        filename = filedialog.asksaveasfilename(
            title="Save As",
            filetypes=[("All Files", "*.*")]
        )
        if filename:
            self.output_file.set(filename)
    
    def browse_key_file(self, var):
        """Browse for key file"""
        filename = filedialog.askopenfilename(
            title="Select Key File",
            filetypes=[("PEM Files", "*.pem"), ("All Files", "*.*")]
        )
        if filename:
            var.set(filename)
    
    def browse_signature_file(self):
        """Browse for signature file"""
        filename = filedialog.askopenfilename(
            title="Select Signature File",
            filetypes=[("Signature Files", "*.sig"), ("All Files", "*.*")]
        )
        if filename:
            self.signature_file.set(filename)
        elif self.selected_file.get() and not filename:
            # Auto-suggest signature filename
            self.signature_file.set(self.selected_file.get() + ".sig")
    
    # Operation methods
    def perform_encryption(self):
        """Perform file encryption"""
        self.clear_log()
        
        input_file = self.selected_file.get()
        output_file = self.output_file.get()
        key_file = self.key_file.get()
        
        # Validate inputs
        if not input_file or not output_file or not key_file:
            messagebox.showerror("Error", "Please select all required files!")
            return
        
        if not os.path.exists(input_file):
            messagebox.showerror("Error", f"Input file not found: {input_file}")
            return
        
        if not os.path.exists(key_file):
            messagebox.showerror("Error", f"Key file not found: {key_file}")
            return
        
        # Perform encryption
        self.log("=" * 50)
        self.log("STARTING ENCRYPTION...")
        self.log("=" * 50)
        self.log(f"Input file: {input_file}")
        self.log(f"Output file: {output_file}")
        self.log(f"Public key: {key_file}")
        self.log("")
        
        self.update_status("Encrypting file...")
        
        try:
            # Capture output
            import io
            from contextlib import redirect_stdout
            
            f = io.StringIO()
            with redirect_stdout(f):
                success = self.encryptor.encrypt_file(input_file, output_file, key_file)
            
            output = f.getvalue()
            self.log(output)
            
            if success:
                self.log("=" * 50)
                self.log("✓ ENCRYPTION COMPLETED SUCCESSFULLY!")
                self.log("=" * 50)
                self.update_status("Encryption completed successfully")
                
                # Ask if user wants to open file location
                if messagebox.askyesno("Success", "Encryption completed!\n\nOpen file location?"):
                    self.open_file_location(output_file)
            else:
                self.log("=" * 50)
                self.log("✗ ENCRYPTION FAILED!")
                self.log("=" * 50)
                self.update_status("Encryption failed")
                messagebox.showerror("Error", "Encryption failed! Check the log for details.")
        
        except Exception as e:
            self.log(f"ERROR: {str(e)}")
            self.update_status("Encryption failed")
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
    
    def perform_decryption(self):
        """Perform file decryption"""
        self.clear_log()
        
        input_file = self.selected_file.get()
        output_file = self.output_file.get()
        key_file = self.key_file.get()
        
        # Validate inputs
        if not input_file or not output_file or not key_file:
            messagebox.showerror("Error", "Please select all required files!")
            return
        
        if not os.path.exists(input_file):
            messagebox.showerror("Error", f"Input file not found: {input_file}")
            return
        
        if not os.path.exists(key_file):
            messagebox.showerror("Error", f"Key file not found: {key_file}")
            return
        
        # Perform decryption
        self.log("=" * 50)
        self.log("STARTING DECRYPTION...")
        self.log("=" * 50)
        self.log(f"Input file: {input_file}")
        self.log(f"Output file: {output_file}")
        self.log(f"Private key: {key_file}")
        self.log("")
        
        self.update_status("Decrypting file...")
        
        try:
            import io
            from contextlib import redirect_stdout
            
            f = io.StringIO()
            with redirect_stdout(f):
                success = self.decryptor.decrypt_file(input_file, output_file, key_file)
            
            output = f.getvalue()
            self.log(output)
            
            if success:
                self.log("=" * 50)
                self.log("✓ DECRYPTION COMPLETED SUCCESSFULLY!")
                self.log("=" * 50)
                self.update_status("Decryption completed successfully")
                
                if messagebox.askyesno("Success", "Decryption completed!\n\nOpen file location?"):
                    self.open_file_location(output_file)
            else:
                self.log("=" * 50)
                self.log("✗ DECRYPTION FAILED!")
                self.log("=" * 50)
                self.update_status("Decryption failed")
                messagebox.showerror("Error", "Decryption failed! Check the log for details.")
        
        except Exception as e:
            self.log(f"ERROR: {str(e)}")
            self.update_status("Decryption failed")
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
    
    def perform_signing(self):
        """Perform file signing"""
        self.clear_log()
        
        input_file = self.selected_file.get()
        signature_file = self.signature_file.get()
        key_file = self.key_file.get()
        
        # Auto-set signature file if not set
        if not signature_file and input_file:
            signature_file = input_file + ".sig"
            self.signature_file.set(signature_file)
        
        # Validate inputs
        if not input_file or not signature_file or not key_file:
            messagebox.showerror("Error", "Please select all required files!")
            return
        
        if not os.path.exists(input_file):
            messagebox.showerror("Error", f"Input file not found: {input_file}")
            return
        
        if not os.path.exists(key_file):
            messagebox.showerror("Error", f"Key file not found: {key_file}")
            return
        
        # Perform signing
        self.log("=" * 50)
        self.log("CREATING DIGITAL SIGNATURE...")
        self.log("=" * 50)
        self.log(f"File: {input_file}")
        self.log(f"Signature: {signature_file}")
        self.log(f"Private key: {key_file}")
        self.log("")
        
        self.update_status("Creating signature...")
        
        try:
            import io
            from contextlib import redirect_stdout
            
            f = io.StringIO()
            with redirect_stdout(f):
                success = self.sig_handler.sign_file(input_file, key_file, signature_file)
            
            output = f.getvalue()
            self.log(output)
            
            if success:
                self.log("=" * 50)
                self.log("✓ SIGNATURE CREATED SUCCESSFULLY!")
                self.log("=" * 50)
                self.update_status("Signature created successfully")
                
                if messagebox.askyesno("Success", "Signature created!\n\nOpen file location?"):
                    self.open_file_location(signature_file)
            else:
                self.log("=" * 50)
                self.log("✗ SIGNATURE CREATION FAILED!")
                self.log("=" * 50)
                self.update_status("Signature creation failed")
                messagebox.showerror("Error", "Signature creation failed! Check the log for details.")
        
        except Exception as e:
            self.log(f"ERROR: {str(e)}")
            self.update_status("Signature creation failed")
            messagebox.showerror("Error", f"Signature creation failed: {str(e)}")
    
    def perform_verification(self):
        """Perform signature verification"""
        self.clear_log()
        
        input_file = self.selected_file.get()
        signature_file = self.signature_file.get()
        key_file = self.key_file.get()
        
        # Validate inputs
        if not input_file or not signature_file or not key_file:
            messagebox.showerror("Error", "Please select all required files!")
            return
        
        if not os.path.exists(input_file):
            messagebox.showerror("Error", f"Input file not found: {input_file}")
            return
        
        if not os.path.exists(signature_file):
            messagebox.showerror("Error", f"Signature file not found: {signature_file}")
            return
        
        if not os.path.exists(key_file):
            messagebox.showerror("Error", f"Key file not found: {key_file}")
            return
        
        # Perform verification
        self.log("=" * 50)
        self.log("VERIFYING DIGITAL SIGNATURE...")
        self.log("=" * 50)
        self.log(f"File: {input_file}")
        self.log(f"Signature: {signature_file}")
        self.log(f"Public key: {key_file}")
        self.log("")
        
        self.update_status("Verifying signature...")
        
        try:
            import io
            from contextlib import redirect_stdout
            
            f = io.StringIO()
            with redirect_stdout(f):
                success = self.sig_handler.verify_signature(input_file, signature_file, key_file)
            
            output = f.getvalue()
            self.log(output)
            
            if success:
                self.log("=" * 50)
                self.log("✓ SIGNATURE VALID - FILE IS AUTHENTIC!")
                self.log("=" * 50)
                self.update_status("Signature verified - file is authentic")
                messagebox.showinfo("Success", "✓ SIGNATURE VALID\n\nThe file is authentic and has not been modified!")
            else:
                self.log("=" * 50)
                self.log("✗ SIGNATURE INVALID - FILE MAY BE TAMPERED!")
                self.log("=" * 50)
                self.update_status("Signature verification failed")
                messagebox.showwarning("Warning", "✗ SIGNATURE INVALID\n\nThe file may have been tampered with or the signature is incorrect!")
        
        except Exception as e:
            self.log(f"ERROR: {str(e)}")
            self.update_status("Signature verification failed")
            messagebox.showerror("Error", f"Signature verification failed: {str(e)}")
    
    def open_file_location(self, filepath):
        """Open file location in file explorer"""
        import platform
        import subprocess
        
        folder = os.path.dirname(os.path.abspath(filepath))
        
        try:
            if platform.system() == "Windows":
                os.startfile(folder)
            elif platform.system() == "Darwin":  # macOS
                subprocess.Popen(["open", folder])
            else:  # Linux
                subprocess.Popen(["xdg-open", folder])
        except Exception as e:
            print(f"Could not open folder: {e}")


def main():
    """Main entry point"""
    root = tk.Tk()
    app = HybridEncryptionGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
