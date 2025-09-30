# file_utils.py

from cryptography.hazmat.primitives import serialization

def save_private_key(private_key, filename="private_key.pem"):
    """Özel anahtarı PEM formatında dosyaya kaydeder."""
    pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )
    with open(filename, 'wb') as f:
        f.write(pem)

def save_public_key(public_key, filename="public_key.pem"):
    """Açık anahtarı PEM formatında dosyaya kaydeder."""
    pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )
    with open(filename, 'wb') as f:
        f.write(pem)

def load_private_key(filename="private_key.pem"):
    """Dosyadan özel anahtarı yükler."""
    with open(filename, "rb") as key_file:
        return serialization.load_pem_private_key(
            key_file.read(),
            password=None,
        )

def load_public_key(filename="public_key.pem"):
    """Dosyadan açık anahtarı yükler."""
    with open(filename, "rb") as key_file:
        return serialization.load_pem_public_key(key_file.read())

def save_signature(signature, filename="signature.sig"):
    """İmzayı dosyaya kaydeder."""
    with open(filename, 'wb') as f:
        f.write(signature)

def load_signature(filename="signature.sig"):
    """İmzayı dosyadan yükler."""
    with open(filename, 'rb') as f:
        return f.read()