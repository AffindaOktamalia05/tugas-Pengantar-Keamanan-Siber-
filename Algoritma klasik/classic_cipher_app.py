import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np

def caesar_encrypt(text, key):
    result = ""
    for char in text.upper():
        if char.isalpha():
            result += chr(((ord(char) - 65 + key) % 26) + 65)
        else:
            result += char
    return result

def caesar_decrypt(text, key):
    result = ""
    for char in text.upper():
        if char.isalpha():
            result += chr(((ord(char) - 65 - key) % 26) + 65)
        else:
            result += char
    return result


def vigenere_encrypt(text, key):
    text, key = text.upper(), key.upper()
    key = (key * (len(text)//len(key) + 1))[:len(text)]
    result = ""
    for i, char in enumerate(text):
        if char.isalpha():
            result += chr(((ord(char) - 65 + ord(key[i]) - 65) % 26) + 65)
        else:
            result += char
    return result

def vigenere_decrypt(text, key):
    text, key = text.upper(), key.upper()
    key = (key * (len(text)//len(key) + 1))[:len(text)]
    result = ""
    for i, char in enumerate(text):
        if char.isalpha():
            result += chr(((ord(char) - 65 - (ord(key[i]) - 65)) % 26) + 65)
        else:
            result += char
    return result

def text_to_numbers(text):
    return [ord(c) - 65 for c in text.upper() if c.isalpha()]

def numbers_to_text(nums):
    return ''.join(chr(int(round(num)) % 26 + 65) for num in nums)

def hill_encrypt(text, key_matrix):
    text = text.replace(" ", "").upper()
    while len(text) % len(key_matrix) != 0:
        text += "X"
    chunks = [text[i:i+len(key_matrix)] for i in range(0, len(text), len(key_matrix))]
    result = ""
    for chunk in chunks:
        vector = np.array(text_to_numbers(chunk))
        cipher_vector = np.dot(key_matrix, vector) % 26
        result += numbers_to_text(cipher_vector)
    return result

def hill_decrypt(text, key_matrix):
    det = int(round(np.linalg.det(key_matrix)))
    det_inv = pow(int(det) % 26, -1, 26)
    key_inv = det_inv * np.round(det * np.linalg.inv(key_matrix)).astype(int) % 26
    chunks = [text[i:i+len(key_matrix)] for i in range(0, len(text), len(key_matrix))]
    result = ""
    for chunk in chunks:
        vector = np.array(text_to_numbers(chunk))
        plain_vector = np.dot(key_inv, vector) % 26
        result += numbers_to_text(plain_vector)
    return result

# ===================== GUI =====================
def process():
    algo = combo_algo.get()
    mode = combo_mode.get()
    text = entry_text.get("1.0", tk.END).strip()
    key = entry_key.get().strip()

    try:
        if algo == "Caesar Cipher":
            k = int(key)
            result = caesar_encrypt(text, k) if mode == "Enkripsi" else caesar_decrypt(text, k)

        elif algo == "Vigenere Cipher":
            if not key.isalpha():
                messagebox.showerror("Error", "Kunci harus berupa huruf!")
                return
            result = vigenere_encrypt(text, key) if mode == "Enkripsi" else vigenere_decrypt(text, key)

        elif algo == "Hill Cipher":
            size = int(len(key)**0.5)
            matrix = np.array([int(x) for x in key.split()]).reshape(size, size)
            result = hill_encrypt(text, matrix) if mode == "Enkripsi" else hill_decrypt(text, matrix)
        else:
            result = "Pilih algoritma terlebih dahulu!"
    except Exception as e:
        messagebox.showerror("Error", f"Terjadi kesalahan: {e}")
        return

    output.delete("1.0", tk.END)
    output.insert(tk.END, result)

# ===================== Window =====================
root = tk.Tk()
root.title("Aplikasi Kriptografi Klasik (Caesar, Vigenere, Hill)")
root.geometry("600x500")
root.resizable(False, False)

tk.Label(root, text="Teks:", font=("Arial", 11, "bold")).pack(anchor="w", padx=10, pady=5)
entry_text = tk.Text(root, height=5, width=70)
entry_text.pack(padx=10)

tk.Label(root, text="Kunci:", font=("Arial", 11, "bold")).pack(anchor="w", padx=10, pady=5)
entry_key = tk.Entry(root, width=40)
entry_key.pack(padx=10)

tk.Label(root, text="Algoritma:", font=("Arial", 11, "bold")).pack(anchor="w", padx=10, pady=5)
combo_algo = ttk.Combobox(root, values=["Caesar Cipher", "Vigenere Cipher", "Hill Cipher"], state="readonly")
combo_algo.pack(padx=10)
combo_algo.current(0)

tk.Label(root, text="Mode:", font=("Arial", 11, "bold")).pack(anchor="w", padx=10, pady=5)
combo_mode = ttk.Combobox(root, values=["Enkripsi", "Dekripsi"], state="readonly")
combo_mode.pack(padx=10)
combo_mode.current(0)

tk.Button(root, text="Proses", command=process, bg="#4CAF50", fg="white", font=("Arial", 11, "bold")).pack(pady=15)

tk.Label(root, text="Hasil:", font=("Arial", 11, "bold")).pack(anchor="w", padx=10)
output = tk.Text(root, height=5, width=70)
output.pack(padx=10, pady=5)

root.mainloop()
