"""핵심 암호화/복호화 모듈 | Core encryption/decryption module"""

import base64
import os
from pathlib import Path

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


class FernetCrypto:
    """Fernet 대칭 암호화 | Fernet symmetric encryption"""

    @staticmethod
    def generate_key() -> bytes:
        return Fernet.generate_key()

    @staticmethod
    def encrypt(data: bytes, key: bytes) -> bytes:
        return Fernet(key).encrypt(data)

    @staticmethod
    def decrypt(data: bytes, key: bytes) -> bytes:
        return Fernet(key).decrypt(data)


class AESCrypto:
    """AES-256-CBC 암호화 | AES-256-CBC encryption"""

    SALT_SIZE = 16
    IV_SIZE = 16
    KEY_SIZE = 32
    ITERATIONS = 480_000

    @staticmethod
    def _derive_key(password: bytes, salt: bytes) -> bytes:
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=AESCrypto.KEY_SIZE,
            salt=salt,
            iterations=AESCrypto.ITERATIONS,
        )
        return kdf.derive(password)

    @classmethod
    def encrypt(cls, data: bytes, password: bytes) -> bytes:
        salt = os.urandom(cls.SALT_SIZE)
        iv = os.urandom(cls.IV_SIZE)
        key = cls._derive_key(password, salt)

        padder = padding.PKCS7(128).padder()
        padded = padder.update(data) + padder.finalize()

        cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
        encrypted = cipher.encryptor().update(padded) + cipher.encryptor().finalize()

        return salt + iv + encrypted

    @classmethod
    def decrypt(cls, data: bytes, password: bytes) -> bytes:
        salt = data[: cls.SALT_SIZE]
        iv = data[cls.SALT_SIZE : cls.SALT_SIZE + cls.IV_SIZE]
        encrypted = data[cls.SALT_SIZE + cls.IV_SIZE :]
        key = cls._derive_key(password, salt)

        cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
        padded = cipher.decryptor().update(encrypted) + cipher.decryptor().finalize()

        unpadder = padding.PKCS7(128).unpadder()
        return unpadder.update(padded) + unpadder.finalize()


class Base64Crypto:
    """Base64 인코딩/디코딩 | Base64 encoding/decoding"""

    @staticmethod
    def encode(data: bytes) -> bytes:
        return base64.b64encode(data)

    @staticmethod
    def decode(data: bytes) -> bytes:
        return base64.b64decode(data)


ALGORITHMS = {
    "fernet": FernetCrypto,
    "aes": AESCrypto,
    "base64": Base64Crypto,
}


def encrypt(data: bytes, algorithm: str, key: bytes | None = None, password: str | None = None) -> bytes:
    if algorithm not in ALGORITHMS:
        raise ValueError(f"Unknown algorithm: {algorithm}")

    if algorithm == "fernet":
        if key is None:
            key = FernetCrypto.generate_key()
        return FernetCrypto.encrypt(data, key)
    elif algorithm == "aes":
        if password is None:
            raise ValueError("AES requires a password")
        return AESCrypto.encrypt(data, password.encode())
    elif algorithm == "base64":
        return Base64Crypto.encode(data)


def decrypt(data: bytes, algorithm: str, key: bytes | None = None, password: str | None = None) -> bytes:
    if algorithm not in ALGORITHMS:
        raise ValueError(f"Unknown algorithm: {algorithm}")

    if algorithm == "fernet":
        if key is None:
            raise ValueError("Fernet requires a key")
        return FernetCrypto.decrypt(data, key)
    elif algorithm == "aes":
        if password is None:
            raise ValueError("AES requires a password")
        return AESCrypto.decrypt(data, password.encode())
    elif algorithm == "base64":
        return Base64Crypto.decode(data)


def encrypt_file(input_path: str, output_path: str, algorithm: str, key: bytes | None = None, password: str | None = None) -> bytes:
    data = Path(input_path).read_bytes()
    encrypted = encrypt(data, algorithm, key=key, password=password)
    Path(output_path).write_bytes(encrypted)
    return encrypted


def decrypt_file(input_path: str, output_path: str, algorithm: str, key: bytes | None = None, password: str | None = None) -> bytes:
    data = Path(input_path).read_bytes()
    decrypted = decrypt(data, algorithm, key=key, password=password)
    Path(output_path).write_bytes(decrypted)
    return decrypted
