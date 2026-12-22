import os
from pathlib import Path
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding


def encrypt_file(filename, public_key_file, replace_original=False):
    with open(public_key_file, "rb") as f:
        public_key = serialization.load_pem_public_key(f.read())

    key = Fernet.generate_key()
    fernet = Fernet(key)

    with open(filename, "rb") as f:
        content = f.read()

    encrypted_content = fernet.encrypt(content)
    encrypted_key = public_key.encrypt(
        key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )

    output = filename + ".enc"
    with open(output, "wb") as f:
        f.write(len(encrypted_key).to_bytes(2, "big"))
        f.write(encrypted_key)
        f.write(encrypted_content)

    if replace_original:
        Path(output).replace(filename)
        print("File cifrato (sostituito):", filename)
    else:
        print("File cifrato:", output)


def decrypt_file(filename, private_key_file, output_directory, overwrite=False):
    with open(private_key_file, "rb") as f:
        private_key = serialization.load_pem_private_key(f.read(), password=None)

    src = Path(filename)
    with open(src, "rb") as f:
        key_length = int.from_bytes(f.read(2), "big")
        encrypted_key = f.read(key_length)
        encrypted_content = f.read()

    key = private_key.decrypt(
        encrypted_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )

    fernet = Fernet(key)
    decrypted_content = fernet.decrypt(encrypted_content)

    out_dir = Path(output_directory)
    out_dir.mkdir(parents=True, exist_ok=True)

    original_name = src.stem if src.suffix == ".enc" else src.name
    output = out_dir / original_name
    mode = "wb" if overwrite else "xb"

    try:
        with open(output, mode) as f:
            f.write(decrypted_content)
        print("File decifrato:", output)
    except FileExistsError:
        print(f"Salto {output}: esiste già (usa overwrite=True per sovrascrivere).")


if __name__ == "__main__":
    directory = "./targets"

    print("\n===== FILE CRYPTOGRAPHY =====")
    print("1. Encrypt files")
    print("2. Decrypt files")
    print("0. Exit")

    choice = input("\nSelect an option: ")

    if choice == "1":
        print("\nStarting encryption...")
        for root, dirs, files in os.walk(directory):
            for filename in files:
                if filename.endswith(".enc"):
                    continue
                filepath = os.path.join(root, filename)
                encrypt_file(filepath, "public_key.pem", replace_original=False)

    elif choice == "2":
        print("\nStarting decryption...")
        for root, dirs, files in os.walk(directory):
            for filename in files:
                if not filename.endswith(".enc"):
                    continue
                filepath = os.path.join(root, filename)
                decrypt_file(filepath, "private_key.pem", "./recovered", overwrite=True)

    elif choice == "0":
        print("Exiting...")
    else:
        print("Invalid option!")