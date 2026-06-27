from cryptography.fernet import Fernet

from app.core.config import settings


def encrypt_token(token: str) -> str:
    return Fernet(settings.token_encryption_key.encode()).encrypt(token.encode()).decode()


def decrypt_token(encrypted_token: str) -> str:
    return Fernet(settings.token_encryption_key.encode()).decrypt(encrypted_token.encode()).decode()
