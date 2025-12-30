# 📸 Fotoğraf Ekleme Rehberi

## 1️⃣ Fotoğrafları Klasöre Koyun

Önce projenizde bir `images` klasörü oluşturun:
```
KafeOtomasyon/
├── app.py
├── images/              ← YENİ KLASÖR
│   ├── logo.png
│   ├── kahve.jpg
│   └── tatlı.jpg
```

## 2️⃣ Kodda Fotoğraf Yükleyin

```python
# Fotoğrafı yükle (200x200 piksel boyutunda)
logo_foto = fotograf_yukle("images/logo.png", 200, 200)

# Eğer fotoğraf yüklendiyse göster
if logo_foto:
    logo_label = tk.Label(frame, image=logo_foto, bg=ORTA_KAHVE)
    logo_label.image = logo_foto  # ÖNEMLİ: Referansı sakla!
    logo_label.pack(pady=10)
```

## 3️⃣ Kullanım Örnekleri

### 📌 Ana Menüde Logo Gösterme
```python
# ana_menuye_don() fonksiyonunda
logo_img = fotograf_yukle("images/kafe_logo.png", 300, 200)
if logo_img:
    logo_label = tk.Label(logo_frame, image=logo_img, bg=ORTA_KAHVE)
    logo_label.image = logo_img
    logo_label.pack(pady=20)
```

### 📌 Ürünlere Fotoğraf Ekleme
```python
# kategori_goster() fonksiyonunda - her ürün için
urun_foto = fotograf_yukle(f"images/{urun.name}.jpg", 80, 80)
if urun_foto:
    foto_label = tk.Label(urun_frame, image=urun_foto, bg=PASTEL_KAHVE)
    foto_label.image = urun_foto
    foto_label.pack(pady=5)
```

### 📌 Masa İkonları
```python
# Masa butonlarına fotoğraf eklemek için
masa_icon = fotograf_yukle("images/masa_icon.png", 40, 40)
if masa_icon:
    btn = tk.Button(masa_buton_frame, image=masa_icon, compound=tk.TOP,
                    text=f"MASA\n{masa_no}", ...)
    btn.image = masa_icon
```

## ⚠️ ÖNEMLİ NOTLAR

1. **Referans Saklama**: Mutlaka `label.image = foto` yapın, yoksa fotoğraf görünmez!
2. **Dosya Formatları**: PNG, JPG, JPEG, GIF, BMP desteklenir
3. **Dosya Yolları**: Mac/Linux: `images/logo.png` | Windows: `images\\logo.png`
4. **Boyutlar**: Küçük boyutlar performansı artırır (max 500x500 önerilen)

## 🎨 Nereden Fotoğraf Bulabilirim?

- **Ücretsiz**: unsplash.com, pexels.com, pixabay.com
- **İkonlar**: flaticon.com, icons8.com
- **Kendi Fotoğraflarınız**: Telefon kameranızdan

## 💡 Şu An Eklemek İstediğiniz Yer?

Hangi kısma fotoğraf eklemek istersiniz?
1. Ana menü logosu
2. Ürün resimleri
3. Masa ikonları
4. Başka bir yer

Söyleyin, o kısma özel kod yazayım! 🚀
