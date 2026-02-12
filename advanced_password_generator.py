import random
import string
import tkinter as tk
from tkinter import messagebox

# ---------- PASSWORD STRENGTH CHECK ----------
def check_strength(password):
    score = 0
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    if len(password) >= 12:
        score += 1

    levels = {
        1: "Very Weak",
        2: "Weak",
        3: "Medium",
        4: "Strong",
        5: "Very Strong"
    }
    return levels.get(score, "Very Weak")


# ---------- PASSWORD GENERATION ----------
def generate_password():
    try:
        length = int(length_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Password length must be a number")
        return

    if length < 8:
        messagebox.showerror("Error", "Password must be at least 8 characters")
        return

    exclude_chars = exclude_entry.get()

    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    # Remove excluded characters
    for ch in exclude_chars:
        lower = lower.replace(ch, "")
        upper = upper.replace(ch, "")
        digits = digits.replace(ch, "")
        symbols = symbols.replace(ch, "")

    if not (lower and upper and digits and symbols):
        messagebox.showerror("Error", "Too many characters excluded")
        return

    # Mandatory characters (security rule)
    password = [
        random.choice(lower),
        random.choice(upper),
        random.choice(digits),
        random.choice(symbols)
    ]

    all_chars = lower + upper + digits + symbols

    for _ in range(length - 4):
        password.append(random.choice(all_chars))

    random.shuffle(password)
    final_password = "".join(password)

    password_entry.delete(0, tk.END)
    password_entry.insert(0, final_password)

    strength = check_strength(final_password)
    strength_label.config(text=f"Strength: {strength}")


# ---------- CLIPBOARD ----------
def copy_password():
    pwd = password_entry.get()
    if not pwd:
        messagebox.showwarning("Warning", "Generate a password first")
        return
    root.clipboard_clear()
    root.clipboard_append(pwd)
    messagebox.showinfo("Copied", "Password copied to clipboard")


# ---------- GUI ----------
root = tk.Tk()
root.title("Secure Password Generator")
root.geometry("420x430")
root.resizable(False, False)

tk.Label(root, text="Secure Password Generator", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="Password Length (min 8)").pack()
length_entry = tk.Entry(root)
length_entry.pack()

tk.Label(root, text="Exclude Characters (optional)").pack(pady=5)
exclude_entry = tk.Entry(root)
exclude_entry.pack()

tk.Button(root, text="Generate Password", command=generate_password).pack(pady=15)

password_entry = tk.Entry(root, width=40, font=("Arial", 10))
password_entry.pack(pady=5)

tk.Button(root, text="Copy to Clipboard", command=copy_password).pack(pady=10)

strength_label = tk.Label(root, text="Strength: ", font=("Arial", 11, "bold"))
strength_label.pack(pady=10)

root.mainloop()
