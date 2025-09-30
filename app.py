# app.py

import streamlit as st
import os
from crypto_utils import generate_keys, hash_image, sign_hash, verify_signature
from file_utils import (
    save_private_key, save_public_key, load_private_key,
    load_public_key, save_signature, load_signature
)

st.set_page_config(page_title="Dijital Resim İmzalama", layout="wide")

st.title("🖼️ Dijital Resim İmzalama ve Doğrulama Modülü")
st.write("Bu uygulama, bir resmin bütünlüğünü ve kaynağını dijital imza ile doğrular.")

# Anahtar dosyaları için klasör
KEYS_DIR = "keys"
if not os.path.exists(KEYS_DIR):
    os.makedirs(KEYS_DIR)

PRIVATE_KEY_PATH = os.path.join(KEYS_DIR, "private_key.pem")
PUBLIC_KEY_PATH = os.path.join(KEYS_DIR, "public_key.pem")
SIGNATURE_PATH = "signature.sig"

# Adım 1: Anahtar Üretimi
st.header("Adım 1: Anahtar Çifti Oluşturma")
if st.button("Yeni Anahtar Çifti Oluştur"):
    private_key, public_key = generate_keys()
    save_private_key(private_key, PRIVATE_KEY_PATH)
    save_public_key(public_key, PUBLIC_KEY_PATH)
    st.success("Yeni özel ve açık anahtar çifti 'keys' klasörüne kaydedildi!")

if os.path.exists(PRIVATE_KEY_PATH):
    st.info(f"✅ Mevcut anahtarlar bulundu: `{PRIVATE_KEY_PATH}` ve `{PUBLIC_KEY_PATH}`")
else:
    st.warning("Lütfen önce bir anahtar çifti oluşturun.")

# İki sütunlu layout
col1, col2 = st.columns(2)

# Adım 2: Resim İmzalama
with col1:
    st.header("Adım 2: Bir Resmi İmzalama")
    uploaded_image_for_signing = st.file_uploader("İmzalamak için bir resim yükleyin", type=["png", "jpg", "jpeg"])

    if uploaded_image_for_signing and st.button("Resmi İmzala"):
        if not os.path.exists(PRIVATE_KEY_PATH):
            st.error("İmzalama için özel anahtar bulunamadı! Lütfen önce anahtar oluşturun.")
        else:
            private_key = load_private_key(PRIVATE_KEY_PATH)
            image_hash = hash_image(uploaded_image_for_signing)
            
            if image_hash:
                signature = sign_hash(private_key, image_hash)
                save_signature(signature, SIGNATURE_PATH)
                st.success("Resim başarıyla imzalandı!")
                st.code(signature.hex(), language="text")
                st.download_button(
                    label="İmza Dosyasını (.sig) İndir",
                    data=signature,
                    file_name="image_signature.sig",
                    mime="application/octet-stream"
                )

# Adım 3: İmzayı Doğrulama
with col2:
    st.header("Adım 3: Bir İmzayı Doğrulama")
    uploaded_image_for_verification = st.file_uploader("Doğrulamak için resmi yükleyin", type=["png", "jpg", "jpeg"])
    uploaded_signature = st.file_uploader("Doğrulamak için imza dosyasını (.sig) yükleyin", type=["sig"])

    if uploaded_image_for_verification and uploaded_signature and st.button("İmzayı Doğrula"):
        if not os.path.exists(PUBLIC_KEY_PATH):
            st.error("Doğrulama için açık anahtar bulunamadı! Lütfen önce anahtar oluşturun.")
        else:
            public_key = load_public_key(PUBLIC_KEY_PATH)
            image_hash = hash_image(uploaded_image_for_verification)
            signature_bytes = uploaded_signature.getvalue()

            is_valid = verify_signature(public_key, signature_bytes, image_hash)

            if is_valid:
                st.success("✅ DOĞRULAMA BAŞARILI: İmza geçerli ve resim değiştirilmemiş.")
            else:
                st.error("❌ DOĞRULAMA BAŞARISIZ: İmza geçersiz! Resim değiştirilmiş veya imza/anahtar yanlış.")