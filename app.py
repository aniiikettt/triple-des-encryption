import customtkinter as ctk
from tkinter import messagebox
from Crypto.Cipher import DES3
import base64
import hashlib

# Set appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Padding function
def pad(text):
    while len(text) % 8 != 0:
        text += ' '
    return text

# Generate a 24-byte Triple DES key
def generate_key(key_str):
    hasher = hashlib.sha256()
    hasher.update(key_str.encode('utf-8'))
    return hasher.digest()[:24]

def encrypt_message(message, key_str):
    try:
        key = generate_key(key_str)
        cipher = DES3.new(key, DES3.MODE_ECB)
        padded_text = pad(message)
        encrypted_text = cipher.encrypt(padded_text.encode('utf-8'))
        return base64.b64encode(encrypted_text).decode('utf-8')
    except Exception as e:
        return f"Encryption error: {str(e)}"

def decrypt_message(encrypted_message, key_str):
    try:
        key = generate_key(key_str)
        cipher = DES3.new(key, DES3.MODE_ECB)
        decoded_encrypted = base64.b64decode(encrypted_message)
        decrypted_text = cipher.decrypt(decoded_encrypted).decode('utf-8')
        return decrypted_text.strip()
    except Exception as e:
        return f"Decryption error: {str(e)}"

# Action handlers
def encrypt_action():
    message = text_message.get("1.0", "end").strip()
    key = entry_key.get().strip()
    if not message or not key:
        messagebox.showwarning("Input Error", "Please enter both message and key.")
        return
    encrypted = encrypt_message(message, key)
    text_encrypted.delete("1.0", "end")
    text_encrypted.insert("end", encrypted)
    status_label.configure(text="✅ Message encrypted successfully!", text_color="lightgreen")

def decrypt_action():
    encrypted_message = text_encrypted.get("1.0", "end").strip()
    key = entry_key.get().strip()
    if not encrypted_message or not key:
        messagebox.showwarning("Input Error", "Please enter both encrypted message and key.")
        return
    decrypted = decrypt_message(encrypted_message, key)
    text_decrypted.delete("1.0", "end")
    text_decrypted.insert("end", decrypted)
    status_label.configure(text="✅ Message decrypted successfully!", text_color="lightgreen")

# GUI setup
app = ctk.CTk()
app.title("🔐 Secure Message Encryption - Triple DES")
app.geometry("1050x700")
app.resizable(True, True)

# Scrollable frame
scrollable_frame = ctk.CTkScrollableFrame(app, width=1000, height=700)
scrollable_frame.pack(expand=True, fill="both", padx=10, pady=10)

# Header
ctk.CTkLabel(scrollable_frame, text="🔐 Triple DES Encryption Tool", font=ctk.CTkFont(size=26, weight="bold")).pack(pady=10)
ctk.CTkLabel(scrollable_frame, text="A secure encryption & decryption system using Triple DES.\nMade by Group 2", font=ctk.CTkFont(size=14), text_color="gray").pack(pady=2)

# Slider
slider = ctk.CTkSlider(master=scrollable_frame, from_=0, to=100)
slider.pack(pady=20)

# Message Frame
message_frame = ctk.CTkFrame(scrollable_frame)
message_frame.pack(pady=15, padx=15, fill="x")

ctk.CTkLabel(message_frame, text="Enter Message:", anchor="w").pack(anchor="w", padx=10, pady=5)
text_message = ctk.CTkTextbox(message_frame, height=100, width=700)
text_message.pack(padx=10, pady=5)

# Key Frame
key_frame = ctk.CTkFrame(scrollable_frame)
key_frame.pack(pady=10, padx=15, fill="x")

ctk.CTkLabel(key_frame, text="Enter Key (for Encryption/Decryption):", anchor="w").pack(anchor="w", padx=10, pady=5)
entry_key = ctk.CTkEntry(key_frame, width=400, show="*")
entry_key.pack(padx=10, pady=5)

# Button Frame
button_frame = ctk.CTkFrame(scrollable_frame, fg_color="transparent")
button_frame.pack(pady=10)

ctk.CTkButton(button_frame, text="Encrypt", command=encrypt_action, fg_color="#00C853", hover_color="#00B44B", width=160, corner_radius=10).pack(side="left", padx=10)
ctk.CTkButton(button_frame, text="Decrypt", command=decrypt_action, fg_color="#2962FF", hover_color="#0039CB", width=160, corner_radius=10).pack(side="left", padx=10)

# Encrypted Message Frame
encrypted_frame = ctk.CTkFrame(scrollable_frame)
encrypted_frame.pack(pady=10, padx=15, fill="x")

ctk.CTkLabel(encrypted_frame, text="Encrypted Message:", anchor="w").pack(anchor="w", padx=10, pady=5)
text_encrypted = ctk.CTkTextbox(encrypted_frame, height=100, width=700)
text_encrypted.pack(padx=10, pady=5)

# Decrypted Message Frame
decrypted_frame = ctk.CTkFrame(scrollable_frame)
decrypted_frame.pack(pady=10, padx=15, fill="x")

ctk.CTkLabel(decrypted_frame, text="Decrypted Message:", anchor="w").pack(anchor="w", padx=10, pady=5)
text_decrypted = ctk.CTkTextbox(decrypted_frame, height=100, width=700)
text_decrypted.pack(padx=10, pady=5)

# Status label
status_label = ctk.CTkLabel(scrollable_frame, text="", font=ctk.CTkFont(size=13))
status_label.pack(pady=5)

# Footer
ctk.CTkLabel(scrollable_frame, text="Made with Group 2", font=ctk.CTkFont(size=12), text_color="gray").pack(side="bottom", pady=10)

# Start GUI
app.mainloop()