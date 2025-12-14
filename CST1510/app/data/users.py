from pathlib import Path

USERS_FILE = Path("DATA/users.txt")


def user_exists(username: str) -> bool:
    if not USERS_FILE.exists():
        return False

    with open(USERS_FILE, "r") as f:
        for line in f:
            stored_username = line.strip().split("|")[0]
            if stored_username == username:
                return True
    return False


def insert_user(username: str, plaintext_password: str, hashed_password: str):
    USERS_FILE.parent.mkdir(exist_ok=True)

    with open(USERS_FILE, "a") as f:
        f.write(f"{username}|{plaintext_password}|{hashed_password}\n")


def get_user(username: str):
    if not USERS_FILE.exists():
        return None

    with open(USERS_FILE, "r") as f:
        for line in f:
            stored_username, plaintext, hashed = line.strip().split("|")
            if stored_username == username:
                return {
                    "username": stored_username,
                    "password": plaintext,
                    "password_hash": hashed
                }
    return None
