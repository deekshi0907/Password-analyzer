import tkinter as tk
from tkinter import messagebox
import re
import random
import string
import hashlib

# Common weak passwords list
weak_passwords = {"123456", "password", "qwerty", "abc123", "111111"}

def check_strength(password, old_password_hashes=set()):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password too short (min 8 chars).")

    # Complexity checks
    if re.search(r"[A-Z]", password): score += 1
    else: feedback.append("Add uppercase letters.")
    
    if re.search(r"[a-z]", password): score += 1
    else: feedback.append("Add lowercase letters.")
    
    if re.search(r"\d", password): score += 1
    else: feedback.append("Add digits.")
    
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): score += 1
    else: feedback.append("Add special characters.")

    # Uniqueness check
    if password.lower() in weak_passwords:
        feedback.append("Password is too common.")

    # Prevent reuse
    hashed = hashlib.sha256(password.encode()).hexdigest()
    if hashed in old_password_hashes:
        feedback.append("Password was used before.")

    # Strength rating
    if score >= 6:
        strength = "Strong"
    elif score >= 4:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, feedback

def suggest_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%^&*()"
    return ''.join(random.choice(chars) for _ in range(length))

# GUI Functions
def analyze_password():
    password = entry.get()
    old_hashes = {hashlib.sha256("OldPass123!".encode()).hexdigest()}
    strength, feedback = check_strength(password, old_hashes)

    result_text = f"Strength: {strength}\n"
    if feedback:
        result_text += "Feedback:\n" + "\n".join(f"- {f}" for f in feedback)
    result_text += f"\nSuggested strong password: {suggest_password()}"

    messagebox.showinfo("Password Analysis", result_text)

# Tkinter Window
root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("400x200")

label = tk.Label(root, text="Enter your password:", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Entry(root, show="*", width=30, font=("Arial", 12))
entry.pack(pady=5)

button = tk.Button(root, text="Analyze", command=analyze_password, font=("Arial", 12))
button.pack(pady=20)

root.mainloop()
