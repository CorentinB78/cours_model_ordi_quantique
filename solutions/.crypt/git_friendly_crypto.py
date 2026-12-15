#!python3
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

class Crypto:
    def __init__(self, password: str):
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=b"",
            iterations=100,
        )
        key = kdf.derive(bytes(password, 'utf-8'))
        key = base64.urlsafe_b64encode(key)
        self._fernet = Fernet(key)

    def encrypt(self, data: bytes):
        return self._fernet.encrypt(data)

    def decrypt(self, data: bytes):
        return self._fernet.decrypt(data)


def _transform_file_line_by_line(input_file_name, output_file_name, transform_line):
    out = []

    with open(input_file_name, "rb") as in_file:
        for line in in_file:
            out.append(transform_line(line))

    with open(output_file_name, "wb") as out_file:
        for line in out:
            out_file.write(line)
    print("Wrote " + output_file_name)

class GitFriendlyCrypto:
    def __init__(self, password: str):
        self._crypto = Crypto(password)

    def _encrypt_line(self, line):
        return self._crypto.encrypt(line) + b"\n"

    def _decrypt_line(self, line):
        return self._crypto.decrypt(line)

    def encrypt(self, input_file_name, output_file_name):
        _transform_file_line_by_line(input_file_name, output_file_name,
                                    self._encrypt_line)

    def decrypt(self, input_file_name, output_file_name):
        _transform_file_line_by_line(input_file_name, output_file_name,
                                    self._decrypt_line)

if __name__ == "__main__":
    list_files = [
        "TP1_matrix_vector_product.py",
        "seance3_statevector.py",
        "seance6_mps.py",
        "seance7_qpe.py",
        "seance13_mpo.py",
    ]

    print("Encrypt (e) or decrypt (d) files?")
    encrypt = input()
    if encrypt == "e":
        encrypt = True
    elif encrypt == "d":
        encrypt = False
    else:
        print("Unclear. Abort.")
        exit()

    print("Which file to decrypt?")
    for k, file in enumerate(list_files):
        print(k, file)
    print("Which number (q to abort)?")
    file_idx = input()
    if file_idx == 'q':
        print("Abort.")
        exit()
    filename = list_files[int(file_idx)]

    if encrypt:
        print("Ready to encrypt", filename)
    else:
        print("Ready to decrypt", filename)

    print("Password?")
    password = input()

    if encrypt:
        print("Confirm password?")
        password2 = input()
        if password != password2:
            print("Different passwords. Abort.")
            exit()

    crypto = GitFriendlyCrypto(password)

    if encrypt:
        crypto.encrypt(filename, ".crypt/" + filename)
    else:
        crypto.decrypt(".crypt/" + filename, filename)

    print("Done.")

