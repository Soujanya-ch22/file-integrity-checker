import hashlib
import json
import os

HASH_FILE = "hashes.json"

def calculate_hash(file_path):
    sha = hashlib.sha256()
    with open(file_path, "rb") as file:
        while True:
            data = file.read(4096)
            if not data:
                break
            sha.update(data)
    return sha.hexdigest()

def load_hashes():
    if os.path.exists(HASH_FILE):
        with open(HASH_FILE, "r") as f:
            return json.load(f)
    return {}

def save_hashes(hashes):
    with open(HASH_FILE, "w") as f:
        json.dump(hashes, f, indent=4)

def add_file(file_path):
    hashes = load_hashes()
    file_hash = calculate_hash(file_path)
    hashes[file_path] = file_hash
    save_hashes(hashes)
    print("✅ File hash saved successfully.")

def check_file(file_path):
    hashes = load_hashes()
    if file_path not in hashes:
        print("❌ File not found. Add file first.")
        return

    current_hash = calculate_hash(file_path)
    if hashes[file_path] == current_hash:
        print("✅ File is SAFE. No changes found.")
    else:
        print("⚠️ WARNING! File has been changed.")

def main():
    print("FILE INTEGRITY CHECKER")
    print("1. Add file")
    print("2. Check file integrity")

    choice = input("Enter choice (1 or 2): ")
    file_path = input("Enter file name: ")

    if choice == "1":
        add_file(file_path)
    elif choice == "2":
        check_file(file_path)
    else:
        print("Invalid choice")

main()