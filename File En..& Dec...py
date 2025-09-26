import os
from tkinter import Tk, filedialog, Button, Label, messagebox
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

# ---------- Encryption Function ----------
def encrypt_file(filename, key):
    cipher = AES.new(key, AES.MODE_EAX)
    with open(filename, 'rb') as f:
        data = f.read()
    ciphertext, tag = cipher.encrypt_and_digest(data)

    file_out = filename + ".enc"
    with open(file_out, 'wb') as f:
        [f.write(x) for x in (cipher.nonce, tag, ciphertext)]

    messagebox.showinfo("Encryption", f"File encrypted successfully!\nSaved as {file_out}")

# ---------- Decryption Function ----------
def decrypt_file(filename, key):
    with open(filename, 'rb') as f:
        nonce, tag, ciphertext = [f.read(x) for x in (16, 16, -1)]

    cipher = AES.new(key, AES.MODE_EAX, nonce)
    data = cipher.decrypt_and_verify(ciphertext, tag)

    file_out = filename.replace(".enc", ".dec")
    with open(file_out, 'wb') as f:
        f.write(data)

    messagebox.showinfo("Decryption", f"File decrypted successfully!\nSaved as {file_out}")

# ---------- Select File for Encryption ----------
def select_file_encrypt():
    filename = filedialog.askopenfilename(title="Select File to Encrypt")
    if filename:
        encrypt_file(filename, secret_key)

# ---------- Select File for Decryption ----------
def select_file_decrypt():
    filename = filedialog.askopenfilename(title="Select File to Decrypt", filetypes=[("Encrypted files", "*.enc")])
    if filename:
        decrypt_file(filename, secret_key)

# ---------- Generate or Load AES Key ----------
key_file = "secret.key"
if os.path.exists(key_file):
    with open(key_file, "rb") as f:
        secret_key = f.read()
else:
    secret_key = get_random_bytes(16)  # AES-128
    with open(key_file, "wb") as f:
        f.write(secret_key)

# ---------- Tkinter UI ----------
root = Tk()
root.title("Secure File Encryption & Decryption")
root.geometry("400x200")

Label(root, text="Secure File Encryption & Decryption", font=("Arial", 14, "bold")).pack(pady=10)

Button(root, text="Encrypt File", command=select_file_encrypt, width=20, bg="lightblue").pack(pady=10)
Button(root, text="Decrypt File", command=select_file_decrypt, width=20, bg="lightgreen").pack(pady=10)

Label(root, text="AES Encryption (128-bit)", font=("Arial", 10)).pack(side="bottom", pady=5)

root.mainloop()
