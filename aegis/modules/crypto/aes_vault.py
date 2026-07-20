
import os
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

class AESVault:
    def encrypt_file(self, file_path, password):
        key = hashlib.sha256(password.encode()).digest()
        iv = os.urandom(16)
        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
        encryptor = cipher.encryptor()
        with open(file_path, 'rb') as f:
            data = f.read()
        # Padding
        padding_len = 16 - (len(data) % 16)
        data += bytes([padding_len]) * padding_len
        encrypted = encryptor.update(data) + encryptor.finalize()
        with open(file_path + ".aegis", 'wb') as f:
            f.write(iv + encrypted)
        print(f"[+] Encrypted {file_path}")
