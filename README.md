# Image Verifier

Bu proje, resim dosyalarının bütünlüğünü ve kaynağını dijital imza teknolojisi kullanarak doğrular. RSA kriptografisi ve SHA-256 hash algoritması ile güvenli imzalama ve doğrulama sağlar.

## Özellikler

- RSA anahtar çifti üretimi (2048-bit)
- Resim içeriğinin SHA-256 hash hesaplaması
- Dijital imza oluşturma ve doğrulama
- Web tabanlı kullanıcı arayüzü (Streamlit)

## Gereksinimler

- Python 3.7+
- Gerekli paketler: `requirements.txt` dosyasında listelenmiştir

## Kurulum

1. Depoyu klonlayın:
   ```bash
   git clone https://github.com/Neuravoid/image_verifier.git
   cd image_verifier
   ```

2. Bağımlılıkları yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

## Kullanım

Uygulamayı başlatmak için:
```bash
streamlit run app.py
```

### Adımlar:
1. **Anahtar Üretimi**: Yeni RSA anahtar çifti oluşturun.
2. **İmzalama**: Bir resim yükleyip dijital imza oluşturun.
3. **Doğrulama**: İmza ve resmi yükleyip geçerliliğini kontrol edin.

## Güvenlik Notları

- Özel anahtarları güvenli bir yerde saklayın.
- İmza dosyalarını (.sig) güvenli şekilde paylaşın.
- Açık anahtarlar herkesle paylaşılabilir.

## Lisans

Bu proje açık kaynak kodludur.