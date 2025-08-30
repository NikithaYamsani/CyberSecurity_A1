import subprocess
import os
import getpass

SEVEN_ZIP = r"C:\Users\babbu\Downloads\cs\7z.exe"

def encrypt_file(file_path):
    if not os.path.isfile(file_path):
        print(f"File not found: {file_path}")
        return
    
    password = getpass.getpass("Enter password to encrypt with: ")
    confirm = getpass.getpass("Confirm password: ")
    if password != confirm:
        print("Passwords do not match. Aborting.")
        return

    out_file = file_path + ".7z"

    if os.path.exists(out_file):
        os.remove(out_file)

    cmd = [SEVEN_ZIP, "a", "-t7z", f"-p{password}", "-mhe", out_file, file_path]

    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if result.returncode == 0:
        print(f"Encrypted → {out_file}")
    else:
        print("Encryption failed.")
        print("DEBUG CMD:", " ".join(cmd))
        print("STDOUT:", result.stdout.strip())
        print("STDERR:", result.stderr.strip())

def decrypt_file(archive_path, output_dir="Decrypted"):
    if not os.path.isfile(archive_path):
        print(f"Archive not found: {archive_path}")
        return
    
    password = getpass.getpass("Enter password to decrypt: ")

    if not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)

    cmd = [SEVEN_ZIP, "x", f"-p{password}", archive_path, f"-o{output_dir}", "-y"]

    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    combined = (result.stdout or "") + (result.stderr or "")
    lowered = combined.lower()

    if result.returncode == 0:
        print(f"Correct password → Files extracted to {output_dir}\\")
    elif "wrong password" in lowered or "incorrect password" in lowered:
        print(" Wrong password. Try again.")
    else:
        print("Decryption failed.")
        print("DEBUG CMD:", " ".join(cmd))
        print("STDOUT:", result.stdout.strip())
        print("STDERR:", result.stderr.strip())

if __name__ == "__main__":
    print("==== Secure File Encryption Tool ====")
    print("1. Encrypt a file")
    print("2. Decrypt a file")
    choice = input("Enter your choice (1/2): ").strip()

    if choice == "1":
        file_path = input("Enter path of file to encrypt: ").strip().strip('"')
        encrypt_file(file_path)

    elif choice == "2":
        archive_path = input("Enter path of archive (.7z) to decrypt: ").strip().strip('"')
        decrypt_file(archive_path)

    else:
        print("[!] Invalid choice. Exiting.")
