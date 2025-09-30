# crypto_utils.py

from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives import serialization
from PIL import Image

def generate_keys():
    """
    2048-bit RSA özel ve açık anahtar çifti üretir.
    Returns:
        tuple: (private_key, public_key) nesnelerini içeren bir tuple.
    """
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )
    public_key = private_key.public_key()
    return private_key, public_key

def hash_image(image_file):
    """
    Bir resim dosyasının içeriğini (piksel verilerini) okur ve SHA-256 hash'ini hesaplar.
    Args:
        image_file: Streamlit'in UploadedFile nesnesi veya dosya yolu.
    Returns:
        bytes: Resmin hash değeri.
    """
    try:
        img = Image.open(image_file)
        # Resmin ham piksel verilerine erişim
        image_bytes = img.tobytes()
        
        digest = hashes.Hash(hashes.SHA256())
        digest.update(image_bytes)
        return digest.finalize()
    except Exception as e:
        print(f"Hashing error: {e}")
        return None

def sign_hash(private_key, data_hash):
    """
    Verilen bir hash değerini özel anahtar ile imzalar (PKCS1v15 padding ile).
    Args:
        private_key: Cryptography private_key nesnesi.
        data_hash: İmzalanacak olan hash değeri (bytes).
    Returns:
        bytes: Dijital imza.
    """
    signature = private_key.sign(
        data_hash,
        padding.PKCS1v15(),
        hashes.SHA256()
    )
    return signature

def verify_signature(public_key, signature, data_hash):
    """
    Verilen imzanın, hash ve açık anahtar kullanılarak geçerli olup olmadığını doğrular.
    Args:
        public_key: Cryptography public_key nesnesi.
        signature: Doğrulanacak imza (bytes).
        data_hash: Orijinal verinin hash'i (bytes).
    Returns:
        bool: İmza geçerliyse True, değilse False.
    """
    try:
        public_key.verify(
            signature,
            data_hash,
            padding.PKCS1v15(),
            hashes.SHA256()
        )
        return True
    except Exception:
        return False