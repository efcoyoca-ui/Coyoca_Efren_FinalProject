"""
models.py

Contains the PasswordEntry class used to represent
stored password credentials.
"""

class PasswordEntry:
    """
    Represents a password record.
    """

    def __init__(self, website, username, password):
        self.website = website
        self.username = username
        self.password = password

    def to_dict(self):
        """
        Converts object to dictionary format.
        """
        return {
            "website": self.website,
            "username": self.username,
            "password": self.password
        }