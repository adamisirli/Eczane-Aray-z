# Eczane Otomasyon Sistemi

Bu proje Python, Tkinter ve SQLite kullanılarak hazırlanmış bir eczane otomasyon uygulamasıdır. Uygulama; yönetici/personel girişi, hasta girişi, ilaç stok yönetimi, hasta kayıtları ve reçete işlemlerini tek bir masaüstü arayüzünde toplamayı amaçlar.

## Kullanılan Teknolojiler

- Python
- Tkinter
- SQLite
- `hashlib` ile şifre hashleme

## Temel Özellikler

- Yönetici/personel ve hasta için ayrı giriş akışı
- Varsayılan yönetici hesabı oluşturma
- İlaç ekleme, listeleme ve stok takibi
- Hasta kaydı ve hasta kullanıcısı oluşturma
- Reçete oluşturma ve reçete içeriklerini takip etme
- SQLite veritabanını uygulama açılışında otomatik hazırlama

## Klasör Yapısı

- `EczaneOtomasyonu/main.py`: Uygulamanın başlangıç dosyası.
- `EczaneOtomasyonu/login_chooser.py`: Giriş türü seçim ekranı.
- `EczaneOtomasyonu/login_auth.py`: Personel, yönetici ve hasta giriş/kayıt ekranları.
- `EczaneOtomasyonu/dashboard.py`: Yönetici/personel paneli.
- `EczaneOtomasyonu/patient_dashboard.py`: Hasta paneli.
- `EczaneOtomasyonu/db_manager.py`: SQLite tablo kurulumları ve veritabanı işlemleri.
- `eczane_otomasyonu_dökümanı.sql`: Veritabanı şema çıktısı.

## Kurulum ve Çalıştırma

1. Python kurulu olduğundan emin olun.
2. Terminali `EczaneOtomasyonu` klasöründe açın.
3. Uygulamayı çalıştırın:

```bash
python main.py
```

Uygulama ilk açıldığında `eczane_otomasyon.db` dosyasını ve gerekli tabloları otomatik oluşturur.

## Varsayılan Giriş

- Kullanıcı adı: `admin`
- Şifre: `admin123`

Hasta girişi için önce hasta kaydı oluşturulmalıdır. Hasta kullanıcı adı olarak TC kimlik numarası kullanılır.

## Notlar

- Veritabanı dosyası uygulamanın çalıştığı klasörde oluşur.
- Türkçe karakterlerin düzgün görünmesi için dosyaların UTF-8 olarak açılması önerilir.
- Teslimden önce `.venv` ve IDE klasörleri zorunlu değilse arşive dahil edilmeyebilir.
