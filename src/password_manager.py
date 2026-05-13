"""
password_manager.py

Contains the PasswordManager class which handles
all password operations.
"""

from models import PasswordEntry
from storage import Storage
from utils import generate_password, check_password_strength


class PasswordManager:
    """
    Main password manager system.
    """

    def __init__(self):
        self.passwords = Storage.load_data()

    def add_password(self):
        """
        Adds a new password entry.
        """

        website = input("Enter website: ")
        username = input("Enter username: ")
        password = input("Enter password: ")

        strength = check_password_strength(password)

        entry = PasswordEntry(
            website,
            username,
            password
        )

        self.passwords.append(entry.to_dict())
        Storage.save_data(self.passwords)

        print(f"\nPassword added successfully!")
        print(f"Password Strength: {strength}")

    def view_passwords(self):
        """
        Displays all saved passwords.
        """

        if not self.passwords:
            print("\nNo saved passwords.")
            return

        print("\n===== SAVED PASSWORDS =====")

        for index, item in enumerate(self.passwords, start=1):
            print(f"""
[{index}]
Website : {item['website']}
Username: {item['username']}
Password: {item['password']}
""")

    def search_password(self):
        """
        Searches passwords by website.
        """

        keyword = input("Enter website keyword: ")

        results = [
            item for item in self.passwords
            if keyword.lower() in item["website"].lower()
        ]

        if not results:
            print("\nNo matching records found.")
            return

        print("\n===== SEARCH RESULTS =====")

        for item in results:
            print(f"""
Website : {item['website']}
Username: {item['username']}
Password: {item['password']}
""")

    def update_password(self):
        """
        Updates existing password entry.
        """

        website = input("Enter website to update: ")

        for item in self.passwords:
            if item["website"].lower() == website.lower():

                new_password = input("Enter new password: ")
                item["password"] = new_password

                Storage.save_data(self.passwords)

                print("\nPassword updated successfully!")
                return

        print("\nWebsite not found.")

    def delete_password(self):
        """
        Deletes password entry.
        """

        website = input("Enter website to delete: ")

        for item in self.passwords:
            if item["website"].lower() == website.lower():

                self.passwords.remove(item)

                Storage.save_data(self.passwords)

                print("\nPassword deleted successfully!")
                return

        print("\nWebsite not found.")

    def auto_generate_password(self):
        """
        Generates secure password automatically.
        """

        try:
            length = int(input("Enter password length: "))

            password = generate_password(length)

            print(f"\nGenerated Password: {password}")

        except ValueError:
            print("\nInvalid length input.")