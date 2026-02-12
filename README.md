# 🔐 Secure Password Generator (Python GUI)

A **secure and advanced password generator** built using **Python and Tkinter**.  
This application generates **strong random passwords** based on user-defined rules and provides **password strength evaluation** with **clipboard integration**.

---

## 🚀 Features

### ✅ Core Features
- Generate random passwords of custom length
- Minimum password length enforcement (8 characters)
- Supports:
  - Lowercase letters
  - Uppercase letters
  - Numbers
  - Special symbols
- Password strength analysis

### ⭐ Advanced Features
- 🔒 **Security rules enforcement**
  - At least one uppercase, lowercase, digit, and symbol
- 🚫 **Exclude specific characters**
- 📊 **Password strength indicator**
- 📋 **Clipboard integration**
- ⚠️ **Input validation & error handling**
- 🖥️ Clean and intuitive **GUI using Tkinter**

---

## 🧠 Password Strength Logic

Password strength is calculated based on:
- Presence of lowercase letters
- Presence of uppercase letters
- Presence of digits
- Presence of special characters
- Length ≥ 12 characters

### Strength Levels:
| Score | Strength |
|------|---------|
| 1 | Very Weak |
| 2 | Weak |
| 3 | Medium |
| 4 | Strong |
| 5 | Very Strong |

---

## 🛠️ Technologies Used

- **Python 3**
- **Tkinter** – GUI development
- **random** – Password generation
- **string** – Character set handling

---

## 📂 Project Structure

Secure_Password_Generator/
│
├── password_generator.py # Main application file
├── README.md # Documentation


---

## ▶️ How to Run (VS Code)

### 1️⃣ Install Python
Check if Python is installed:
```bash
python --version

If not installed, download from:
👉 https://www.python.org/downloads/

2️⃣ Run the Program
python password_generator.py


⚠️ No external libraries are required.

🖥️ How to Use

Enter desired password length (minimum 8)

Optionally enter characters to exclude

Click Generate Password

View password strength

Click Copy to Clipboard to copy password

❗ Common Errors & Solutions
❌ Password length less than 8

✔️ Solution: Enter a number ≥ 8

❌ Password length not a number

✔️ Solution: Enter numeric values only

❌ Too many excluded characters

✔️ Solution: Exclude fewer characters to maintain complexity

🎯 Learning Outcomes

GUI programming with Tkinter

Secure password generation techniques

Input validation and error handling

Clipboard operations in Python

Password strength evaluation logic

🌱 Future Enhancements

Save generated passwords securely

Dark mode UI

Export passwords to file

Password entropy calculation

Mobile app version

👩‍💻 Author

Swarali Vishnu Suryawanshi
Second Year IT Engineering Student
SPPU – NBN Sinhgad Technical Institute Campus