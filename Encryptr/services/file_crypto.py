import os
import struct
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

MAGIC = b"ENCRYPTR"
VERSION = 1
SALT_SIZE = 16
NONCE_SIZE = 12
ITERATIONS = 200_000
_HEADER = struct.Struct(">8sBBI16s12s")
_ALGORITHMS = {1: "AES-256-GCM", 2: "ChaCha20-Poly1305"}
_NAME_TO_ID = {"AES": 1, "AES-256-GCM": 1, "ChaCha20": 2, "ChaCha20-Poly1305": 2}


def _derive_key(password: str, salt: bytes, algorithm_id: int) -> bytes:
    if not password:
        raise ValueError("A non-empty password is required.")
    length = 32
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=length,
        salt=salt,
        iterations=ITERATIONS,
    )
    return kdf.derive(password.encode("utf-8"))


def encrypt_bytes(data: bytes, password: str, algorithm: str = "AES") -> bytes:
    """Encrypt arbitrary bytes into an Encryptr .enc container."""
    try:
        algorithm_id = _NAME_TO_ID[algorithm]
    except KeyError:
        raise ValueError("Choose AES or ChaCha20 for file encryption.") from None

    salt = os.urandom(SALT_SIZE)
    nonce = os.urandom(NONCE_SIZE)
    key = _derive_key(password, salt, algorithm_id)
    header = _HEADER.pack(MAGIC, VERSION, algorithm_id, ITERATIONS, salt, nonce)

    cipher = AESGCM(key) if algorithm_id == 1 else ChaCha20Poly1305(key)
    ciphertext = cipher.encrypt(nonce, data, header)
    return header + ciphertext


def decrypt_bytes(blob: bytes, password: str) -> tuple[bytes, str]:
    """Decrypt an Encryptr .enc container; reject malformed/tampered data."""
    if len(blob) < _HEADER.size + 16:
        raise ValueError("This file is too small to be a valid Encryptr file.")

    header = blob[:_HEADER.size]
    magic, version, algorithm_id, iterations, salt, nonce = _HEADER.unpack(header)
    if magic != MAGIC or version != VERSION:
        raise ValueError("Unsupported file format or Encryptr file version.")
    if algorithm_id not in _ALGORITHMS:
        raise ValueError("Unknown encryption algorithm.")
    if iterations != ITERATIONS:
        raise ValueError("Unsupported key-derivation settings.")

    key = _derive_key(password, salt, algorithm_id)
    cipher = AESGCM(key) if algorithm_id == 1 else ChaCha20Poly1305(key)
    try:
        plaintext = cipher.decrypt(nonce, blob[_HEADER.size:], header)
    except Exception:
        raise ValueError("Decryption failed: wrong password or corrupted file.") from None
    return plaintext, _ALGORITHMS[algorithm_id]


def encrypt_file(input_path: str, output_path: str, password: str, algorithm: str) -> tuple[int, int]:
    with open(input_path, "rb") as source:
        original = source.read()
    encrypted = encrypt_bytes(original, password, algorithm)
    with open(output_path, "wb") as target:
        target.write(encrypted)
    return len(original), len(encrypted)


def decrypt_file(input_path: str, output_path: str, password: str) -> tuple[int, int, str]:
    with open(input_path, "rb") as source:
        encrypted = source.read()
    plaintext, algorithm = decrypt_bytes(encrypted, password)
    with open(output_path, "wb") as target:
        target.write(plaintext)
    return len(encrypted), len(plaintext), algorithm
