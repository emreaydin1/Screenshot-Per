# 📸 Screenshot Per

**Screenshot Per**, periyodik ekran görüntüsü alma uygulamasıdır. Belirlediğiniz zaman aralıklarında otomatik olarak ekran görüntüleri alır ve organize eder.

## 🚀 Özellikler

- **⏰ Periyodik Çekim**: Anlık, 15dk, 30dk, 1sa, 2sa, 4sa gibi farklı zamanlarda otomatik çekim
- **🎛️ Esnek Sıklık**: 4 farklı sıklık seçeneği (Hızlı, Normal, Yavaş, Özel)
- **📁 Otomatik Organizasyon**: Tarih ve gün adıyla klasörlerde düzenli saklama
- **🎨 Modern Arayüz**: Koyu tema, kompakt tasarım, logo desteği
- **⚙️ Ayarlanabilir**: Sıklık ve klasör ayarları
- **📊 İlerleme Takibi**: Çekim sayısı ve ilerleme çubuğu
- **🖥️ Masaüstü Uygulaması**: Her zaman üstte, minimal alan kaplar

## 📦 Kurulum

### Yöntem 1: Executable Dosya (Önerilen)
1. `dist/ScreenshotPer.exe` dosyasını indirin
2. Çift tıklayarak çalıştırın
3. Python kurulumu gerekmez

### Yöntem 2: Python Kaynak Kodu
```bash
# Gereksinimleri kurun
pip install -r requirements.txt

# Uygulamayı çalıştırın
python screenshot_app.py
```

## 🎯 Kullanım

### Temel Kullanım
1. **▶️ Başlat** butonuna tıklayın
2. Uygulama anlık, 30dk ve 1sa sonra otomatik çekim yapacak
3. **📷 Şimdi** ile manuel çekim yapabilirsiniz
4. **📁 Klasör** ile çekimlerin bulunduğu klasörü açabilirsiniz

### Sıklık Ayarları
1. **⚙️ Ayarlar** butonuna tıklayın
2. **"Ekran Görüntüsü Sıklığı"** dropdown'ından seçim yapın:
   - **Hızlı**: 15dk, 30dk, 1sa
   - **Normal**: 30dk, 1sa, 2sa (varsayılan)
   - **Yavaş**: 1sa, 2sa, 4sa
   - **Özel**: 5dk, 15dk, 30dk

### Dosya Organizasyonu
Ekran görüntüleri şu yapıda saklanır:
```
Desktop/
└── Periyodik Ekran Görüntüleri/
    └── DD.MM.YYYY GünAdı/
        ├── ss_HH.MM.SS.png
        ├── ss_HH.MM.SS_15dk.png
        └── ss_HH.MM.SS_1sa.png
```

## 🛠️ Gereksinimler

### Executable için
- Windows 10/11
- 50 MB disk alanı

### Python kaynak kodu için
- Python 3.8+
- tkinter (genellikle Python ile birlikte gelir)
- PIL (Pillow)
- schedule

## 📋 Sistem Gereksinimleri

- **İşletim Sistemi**: Windows 10/11
- **RAM**: 100 MB
- **Disk**: 50 MB
- **Ekran**: 1024x768 minimum

## 🎨 Ekran Görüntüleri

### Ana Pencere
```
┌─────────────────────────────────────┐
│ [LOGO] Screenshot Per               │
├─────────────────────────────────────┤
│ 🟢 Hazır                0 adet      │
├─────────────────────────────────────┤
│ ▶️ Başlat  📷 Şimdi    📁  ⚙️      │
├─────────────────────────────────────┤
│ ████████████████████████████████    │
├─────────────────────────────────────┤
│ ⏰ Anlık, 30dk, 1sa, 2sa otomatik  │
└─────────────────────────────────────┘
```

## 🔧 Geliştirme

### Kaynak Kodu Yapısı
```
ss_program/
├── screenshot_app.py      # Ana uygulama
├── logo.jpg              # Uygulama logosu
├── requirements.txt      # Python gereksinimleri
├── screenshot_per.spec   # PyInstaller konfigürasyonu
└── README.md            # Bu dosya
```

### Paketleme
```bash
# PyInstaller ile paketleme
pyinstaller screenshot_per.spec
```

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/AmazingFeature`)
3. Commit yapın (`git commit -m 'Add some AmazingFeature'`)
4. Branch'i push edin (`git push origin feature/AmazingFeature`)
5. Pull Request oluşturun

## 📞 İletişim

Sorularınız için issue açabilirsiniz.

---

**Screenshot Per** - Periyodik ekran görüntüsü alma uygulaması