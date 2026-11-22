from pathlib import Path

import bcrypt
# Path is built from this file location, so works wherever the project folder is 
USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"


def generate_hash(password):
    """Turn a password into a bcrypt hash (returned as text)."""
    byte_password = password.encode("utf-8")    # bcrypt works with bytes not text
    salt = bcrypt.gensalt()                     # randomised salt
    hashed = bcrypt.hashpw(byte_password, salt) 
    return hashed.decode("utf-8")               # converted back to text so as to be stored in a file


def is_valid_hash(password, hashed):
    """True if the password matches the stored hash."""
    # checkpw checks the salt in the hash
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))

def check_password(password):
    """Return a list of problems (empty list = password is fine)"""
    problems = [] # collect every problem so that the user sees them at once
    if len(password)<8:
        problems.append("at least 8 characters")
    if not any(c.isdigit() for c in password): # any() is true if atleast one character is a digit
       problems.append("a number")
    if not any(c.isupper() for c in password):
        problems.append("a capital letter")
    return problems
    
def load_users(path=USERS_FILE):
    """Read the file once and returns {username: hash}"""
    users = {}
    if not path.exists():
        return users
    with open(path, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            name, stored_hash = line.split(",", 1) # splits the name and hash
            users[name.lower()] = stored_hash      # lowercase key so that usernames match
    return users

def user_exists(username, path=USERS_FILE):
    """True if this username is already in the file."""
     # `in` on a dict is a quick key lookup, no loop needed
    return username.strip().lower() in load_users(path)


def register_user(username, password, path=USERS_FILE):
    """Add a new user. Returns (True or False, a message)."""
    username = username.strip()
    if username == "" or "," in username: # A comma would ruin the username, hash format.
        return False, "Username cannot be empty or contain a comma."
    if user_exists(username, path):
        return False, "That username is already taken."
    problems = check_password(password)
    if problems: # An empty list is false so only runs if there is something in problems
        return False, "Password needs: " + ", ".join(problems) + "."

    path.parent.mkdir(exist_ok=True) # makes a DATA folder if its missing
    with open(path, "a") as file:    # appends new users to previous users
        file.write(f"{username},{generate_hash(password)}\n")
    return True, "Registered. You can log in now."


def login_user(username, password, path=USERS_FILE):
    """Check a username and password. Returns (True or False, a message)."""
    users = load_users(path)
    stored_hash = users.get(username.strip().lower()) # .get() gives None instead of crashing if missing
    if stored_hash and is_valid_hash(password, stored_hash):
        return True, "Welcome back!"
    return False, "Wrong username or password." # Same message for unknown user and wrong password, on purpose:

def main():
    """A small menu to try it out."""
    while True:
        print("\n1. Register\n2. Log in\n3. Exit")
        choice = input("> ")
        if choice == "3":
            print("Goodbye!")
            break
        if choice in ("1", "2"):
            name = input("Username: ")
            password = input("Password: ")
            if choice == "1":
                ok, message = register_user(name, password)
            else:
                ok, message = login_user(name, password)
            print(("OK: " if ok else "NO: ") + message)


if __name__ == "__main__":
    main()