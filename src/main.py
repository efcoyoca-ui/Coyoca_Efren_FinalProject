"""
main.py
Entry point of the SecureVault Password Manager CLI.
"""

from password_manager import PasswordManager

def display_menu():
    """
    Displays application menu.
    """
    print("""
=====================================
      SECUREVAULT PASSWORD MANAGER
=====================================

1. Add Password
2. View Passwords
3. Search Password
4. Update Password
5. Delete Password
6. Generate Password
7. Exit

=====================================""")

def main():
    """
    Main application loop.
    """
    # Siguraduhin na ang password_manager.py ay nasa loob din ng 'src' folder
    manager = PasswordManager()

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            manager.add_password()
        elif choice == "2":
            manager.view_passwords()
        elif choice == "3":
            manager.search_password()
        elif choice == "4":
            manager.update_password()
        elif choice == "5":
            manager.delete_password()
        elif choice == "6":
            manager.auto_generate_password()
        elif choice == "7":
            print("\nThank you for using SecureVault!")
            break
        else:
            print("\nInvalid menu choice. Please try again.")

if __name__ == "__main__":
    main()