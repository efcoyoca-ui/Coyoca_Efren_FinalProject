"""
storage.py

Handles loading and saving password data using JSON.
"""

import json
import os


class Storage:
    """
    Handles file operations.
    """

    FILE_PATH = "data/passwords.json"

    @staticmethod
    def load_data():
        """
        Loads password data from JSON file.
        """
        if not os.path.exists(Storage.FILE_PATH):
            return []

        with open(Storage.FILE_PATH, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []

    @staticmethod
    def save_data(data):
        """
        Saves password data to JSON file.
        """
        with open(Storage.FILE_PATH, "w") as file:
            json.dump(data, file, indent=4)