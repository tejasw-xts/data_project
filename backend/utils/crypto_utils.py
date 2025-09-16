import base64
from Crypto.Cipher import AES

SECRET_KEY = "1234567890123456"  # must be 16/24/32 bytes

def encrypt_value(plaintext: str) -> str:
    """Encrypt a string and return base64"""
    if not plaintext:
        return None
    cipher = AES.new(SECRET_KEY.encode("utf-8"), AES.MODE_EAX)
    nonce = cipher.nonce
    ciphertext, tag = cipher.encrypt_and_digest(plaintext.encode("utf-8"))
    return base64.b64encode(nonce + ciphertext).decode("utf-8")

def decrypt_value(encrypted: str) -> str:
    """Decrypt a base64 string back to plaintext. 
    If it's not valid encrypted data, return as-is."""
    if not encrypted:
        return None
    try:
        raw = base64.b64decode(encrypted)
        nonce, ciphertext = raw[:16], raw[16:]
        cipher = AES.new(SECRET_KEY.encode("utf-8"), AES.MODE_EAX, nonce=nonce)
        plaintext = cipher.decrypt(ciphertext)
        return plaintext.decode("utf-8")
    except Exception:
        # If value is not valid Base64 or not encrypted, return it directly
        return encrypted
