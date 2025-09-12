from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64

KEY = b"thisis32bitlongpassphraseimusing"  # 32 bytes key for AES-256


def encrypt(text: str) -> str:
    cipher = AES.new(KEY, AES.MODE_CBC)
    ct_bytes = cipher.encrypt(pad(text.encode("utf-8"), AES.block_size))
    iv = base64.b64encode(cipher.iv).decode("utf-8")
    ct = base64.b64encode(ct_bytes).decode("utf-8")
    return iv + ":" + ct


def decrypt(enc_text: str) -> str:
    """Safely decrypt text. If value is not in 'iv:ct' format, return as-is."""
    if not enc_text:
        return ""

    try:
        parts = enc_text.split(":")
        if len(parts) != 2:
            # Not encrypted, return original (plain text)
            return enc_text

        iv, ct = parts
        iv = base64.b64decode(iv)
        ct = base64.b64decode(ct)
        cipher = AES.new(KEY, AES.MODE_CBC, iv)
        pt = unpad(cipher.decrypt(ct), AES.block_size)
        return pt.decode("utf-8")
    except Exception as e:
        # Log error and return original so API doesn’t break
        print(f"[decrypt] Error: {e} | value={enc_text}")
        return enc_text

# -------------------------
# Masking helpers (improved)
# -------------------------

def mask_name(name: str) -> str:
    """Mask name like Jo***oe. Handles short names safely."""
    if not name:
        return ""
    if len(name) <= 2:
        return "*" * len(name)
    return name[:2] + "*" * (len(name) - 4) + name[-2:]


def mask_username(username: str) -> str:
    """Mask username like jo***"""
    if not username:
        return ""
    if len(username) <= 2:
        return "*" * len(username)
    return username[:2] + "*" * (len(username) - 2)


def mask_email(email: str) -> str:
    """Mask email like te***@domain.com"""
    if not email or "@" not in email:
        return mask_name(email)
    local, domain = email.split("@", 1)
    if len(local) <= 2:
        masked_local = local[0] + "*" * (len(local) - 1)
    else:
        masked_local = local[:2] + "*" * (len(local) - 2)
    return f"{masked_local}@{domain}"


def mask_phone(phone: str) -> str:
    """Mask phone like 98****45"""
    if not phone:
        return ""
    if len(phone) <= 4:
        return "*" * len(phone)
    return phone[:2] + "*" * (len(phone) - 4) + phone[-2:]


def mask_link_url(url: str) -> str:
    """Mask link URL like https://do***.com/..."""
    if not url:
        return ""
    if len(url) < 12:
        return mask_name(url)

    # keep scheme and first domain part
    try:
        from urllib.parse import urlparse
        parsed = urlparse(url if url.startswith("http") else "http://" + url)
        domain = parsed.netloc
        if "." in domain:
            parts = domain.split(".")
            main = parts[0]
            masked_main = main[:2] + "***" if len(main) > 2 else main[0] + "*"
            domain = masked_main + "." + ".".join(parts[1:])
        return f"{parsed.scheme}://{domain}/..."
    except Exception:
        return url[:6] + "***"
    

def mask_company_name(name: str) -> str:
    """Mask company name like Mi***ft"""
    if not name:
        return ""
    if len(name) <= 2:
        return "*" * len(name)
    return name[:2] + "*" * (len(name) - 4) + name[-2:]
