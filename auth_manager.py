import json
import os

class AuthManager:

    def __init__(self, file_path="data/users.json"):
        self.file_path = file_path

        # Create file if not exists
        if not os.path.exists(self.file_path):
            os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
            with open(self.file_path, "w") as f:
                json.dump({}, f)

    # ---------------- LOAD USERS ----------------
    def load_users(self):
        try:
            with open(self.file_path, "r") as f:
                return json.load(f)
        except:
            return {}

    # ---------------- SAVE USERS ----------------
    def save_users(self, users):
        with open(self.file_path, "w") as f:
            json.dump(users, f, indent=4)

    # ---------------- REGISTER ----------------
    def register(self, username, password,confirm_password):

        if not username or not password:
            return False, "Username and password cannot be empty"
        if password!=confirm_password:
            return False, "Passwords do not match"


        users = self.load_users()

        if username in users:
            return False, "User already exists. Please login."

        users[username] = password
        self.save_users(users)

        return True, "Registration successful! Please login."

    # ---------------- LOGIN ----------------
    def login(self, username, password):

        users = self.load_users()

        if username not in users:
            return False, "User not found. Please register."

        if users[username] != password:
            return False, "Incorrect password"

        return True, "Login successful!"