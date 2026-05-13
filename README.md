# STUDENT GRADING SYSTEM - FINAL PROJECT
**Developer:** Coyoca, Efren  
**Section:** BSCS-1B  
**Course:** Intermediate Programming  

# SecureVault Password Manager CLI 🔐

A professional and secure Command Line Interface (CLI) application built with Python. This tool allows users to manage, store, and generate passwords efficiently. This project is the Final Requirement for **Intermediate Programming**.

## 🚀 Key Features
* **Add Password**: Securely save new account credentials.
* **View Passwords**: Display all saved records in a clean, organized table.
* **Search Password**: Quickly find specific accounts using keywords.
* **Update Password**: Modify existing passwords for any saved account.
* **Delete Password**: Remove accounts that are no longer needed.
* **Auto-Generate Password**: Create strong, randomized passwords for better security.
* **Data Persistence**: Automatically saves and loads data via `data/passwords.json`.

## 📁 Project Structure
```text
COYOCA_EFREN_FINALPROJECT/
├── data/                 # Directory for the passwords.json file
├── src/                  # Contains all Python source files
│   ├── main.py           # Application entry point
│   ├── password_manager.py # Main system logic and operations
│   ├── storage.py        # Logic for JSON data handling
│   ├── models.py         # Data structures and classes
│   └── utils.py          # Helper functions
└── README.md             # Project documentation
***

