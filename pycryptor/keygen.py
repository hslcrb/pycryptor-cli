"""키 생성 및 관리 모듈 | Key generation and management module"""

import os
from pathlib import Path

from .crypto import FernetCrypto


def generate_key(algorithm: str = "fernet") -> bytes:
    if algorithm == "fernet":
        return FernetCrypto.generate_key()
    elif algorithm == "aes":
        return os.urandom(32)
    else:
        raise ValueError(f"Key generation not supported for: {algorithm}")


def save_key(key: bytes, path: str) -> Path:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(key)
    os.chmod(p, 0o600)
    return p


def load_key(path: str) -> bytes:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Key file not found: {path}")
    return p.read_bytes()


def generate_and_save(algorithm: str, path: str) -> bytes:
    key = generate_key(algorithm)
    save_key(key, path)
    return key
