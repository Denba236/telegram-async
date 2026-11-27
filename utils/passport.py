"""
Telegram Passport decryption utilities.

Provides functions to decrypt data received via Telegram Passport.
Uses the cryptography library (optional dependency).

Usage:
    pip install telegram-async[ssl]
    
    from telegram_async.utils.passport import decrypt_passport_data
    decrypted = decrypt_passport_data(passport_data, private_key)
"""
import hashlib
import json
from typing import Dict, Any, Optional, Tuple
from dataclasses import dataclass


def _compute_secret_hash(secret: bytes, field: str) -> bytes:
    """Compute SHA512 hash of secret + field name."""
    data = secret + field.encode()
    return hashlib.sha512(data).digest()


def _aes_decrypt(data: bytes, key: bytes, iv: bytes) -> bytes:
    """Decrypt data using AES-256-CBC."""
    try:
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        from cryptography.hazmat.backends import default_backend
        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
        decryptor = cipher.decryptor()
        padded = decryptor.update(data) + decryptor.finalize()
        # Remove PKCS7 padding
        pad_len = padded[-1]
        if pad_len > 0 and pad_len <= 32:
            return padded[:-pad_len]
        return padded
    except ImportError:
        raise ImportError(
            "cryptography is required for passport decryption. "
            "Install it with: pip install telegram-async[ssl]"
        )


def decrypt_passport_data(
    encrypted_data: str,
    data_hash: str,
    secret: bytes,
    field_name: str
) -> Optional[Dict[str, Any]]:
    """
    Decrypt a single encrypted passport element.

    Args:
        encrypted_data: Base64-encoded encrypted data string
        data_hash: Base64-encoded hash of the data
        secret: 32-byte secret derived from credentials.secret
        field_name: Type of passport element (e.g., "personal_details", "passport")

    Returns:
        Decrypted data as dict, or None if hash doesn't match
    """
    import base64

    data_bytes = base64.b64decode(encrypted_data)
    hash_bytes = base64.b64decode(data_hash)

    # Compute key and iv from secret + field name
    secret_hash = _compute_secret_hash(secret, field_name)
    key = secret_hash[:32]
    iv = secret_hash[32:48]

    try:
        decrypted = _aes_decrypt(data_bytes, key, iv)
    except Exception:
        return None

    # Verify hash
    computed_hash = hashlib.sha256(decrypted).digest()
    if computed_hash != hash_bytes:
        return None

    return json.loads(decrypted.decode('utf-8'))


def decrypt_credentials_secret(
    encrypted_secret: str,
    private_key_pem: str,
    passphrase: Optional[str] = None
) -> Optional[bytes]:
    """
    Decrypt the credentials secret using the bot's private key.

    Args:
        encrypted_secret: Base64-encoded encrypted secret from EncryptedCredentials
        private_key_pem: PEM-encoded private key
        passphrase: Optional passphrase for the private key

    Returns:
        32-byte decrypted secret, or None on failure
    """
    import base64

    try:
        from cryptography.hazmat.primitives import serialization, hashes
        from cryptography.hazmat.primitives.asymmetric import padding
        from cryptography.hazmat.backends import default_backend
    except ImportError:
        raise ImportError(
            "cryptography is required for passport decryption. "
            "Install it with: pip install telegram-async[ssl]"
        )

    try:
        private_key = serialization.load_pem_private_key(
            private_key_pem.encode(),
            password=passphrase.encode() if passphrase else None,
            backend=default_backend()
        )
    except Exception:
        return None

    secret_bytes = base64.b64decode(encrypted_secret)

    try:
        decrypted = private_key.decrypt(
            secret_bytes,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA1()),
                algorithm=hashes.SHA1(),
                label=None
            )
        )
    except Exception:
        return None

    return decrypted


def decrypt_passport(credentials_secret: str, credentials_hash: str, private_key_pem: str,
                     passport_data: Dict[str, Any],
                     passphrase: Optional[str] = None) -> Dict[str, Any]:
    """
    Fully decrypt all passport elements.

    Args:
        credentials_secret: Encrypted secret from EncryptedCredentials
        credentials_hash: Hash from EncryptedCredentials
        private_key_pem: Bot's private key (PEM format)
        passport_data: Dict with 'data' list and 'credentials' from PassportData
        passphrase: Optional private key passphrase

    Returns:
        Dict mapping element types to decrypted data
    """
    secret = decrypt_credentials_secret(credentials_secret, private_key_pem, passphrase)
    if not secret:
        raise ValueError("Failed to decrypt credentials secret")

    result = {}
    for element in passport_data.get('data', []):
        elem_type = element.get('type')
        encrypted_data = element.get('data')
        data_hash = element.get('hash')

        if encrypted_data and data_hash:
            decrypted = decrypt_passport_data(encrypted_data, data_hash, secret, elem_type)
            if decrypted:
                result[elem_type] = decrypted

    return result
