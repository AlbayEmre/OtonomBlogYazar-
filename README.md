# 🤖 Otonom Teknik Blog Yazarı

**Yapay zeka destekli, tam otomatik blog yazma aracı**

CrewAI ve DeepSeek ile güçlendirilmiş, profesyonel teknik bloglar oluşturan gelişmiş CLI uygulaması.

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![CrewAI](https://img.shields.io/badge/CrewAI-0.80.0-green.svg)](https://github.com/joaomdmoura/crewAI)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## ✨ Özellikler

### 🎨 Modern Terminal UI
- Renkli ve interaktif arayüz (Rich)
- Progress bar ve animasyonlar
- Tablo görünümleri
- Markdown önizleme

### 🤖 AI Destekli İçerik
- **Araştırmacı Ajan:** DuckDuckGo ile otomatik araştırma
- **Yazar Ajan:** Profesyonel blog yazımı
- **DeepSeek LLM:** Güçlü dil modeli

### 📄 Çoklu Format Export
- ✅ **Markdown** (.md) - Ham metin
- ✅ **HTML** (.html) - Web görünümü
- ✅ **Word** (.docx) - Profesyonel, renkli format
- ⚠️ **PDF** - HTML'den manuel çeviri

### ⚙️ Özelleştirme
- **Uzunluk:** Kısa (500-800), Orta (800-1500), Uzun (1500+)
- **Ton:** Formal, Casual, Teknik
- **Dil:** Türkçe, English
- **Format:** Çoklu seçim

### 📊 SEO ve Analiz
- Kelime sayısı
- Okunabilirlik skoru
- Okuma süresi
- SEO önerileri
- Başlık analizi

### 📚 Blog Yönetimi
- Otomatik kayıt ve arşivleme
- Tarih/saat ile organize
- Metadata sistemi
- Arama ve görüntüleme
- İstatistikler

---

## 🚀 Hızlı Başlangıç

### Gereksinimler

- Python 3.12+
- DeepSeek API Key ([buradan alın](https://platform.deepseek.com))

### Kurulum

```bash
# 1. Repoyu klonlayın
git clone https://github.com/kullaniciadi/otonom-blog-yazari.git
cd otonom-blog-yazari

# 2. Virtual environment oluşturun
python -m venv venv

# Windows
.\venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# 3. Bağımlılıkları yükleyin
pip install -r requirements.txt

# 4. .env dosyası oluşturun
echo "DEEPSEEK_API_KEY=your_api_key_here" > .env
```

### Kullanım

```bash
python main.py
```

---

## 📖 Kullanım Rehberi

### Ana Menü

```
╔══════════════════════════════════════════════════════════════╗
║          🤖 OTONOM TEKNİK BLOG YAZARI 🤖                    ║
║                    v2.0 - Gelişmiş Versiyon                  ║
╚══════════════════════════════════════════════════════════════╝

Ne yapmak istersiniz?
❯ 🆕 Yeni Blog Oluştur
  📚 Blog Geçmişi
  ⚙️  Ayarlar
  📊 İstatistikler
  ❓ Yardım
  ❌ Çıkış
```

### Blog Oluşturma

1. **Konu Girin**
   ```
   📝 Blog konusu: Python ile Web Scraping
   ```

2. **Ayarları Yapılandırın**
   - Uzunluk: Orta (800-1500 kelime)
   - Ton: Teknik
   - Dil: Türkçe
   - Formatlar: md, html, docx

3. **Bekleyin** (3-5 dakika)
   - 🔍 Araştırmacı ajan çalışıyor
   - ✍️ Yazar ajan blog oluşturuyor

4. **Sonuçları Görün**
   ```
   ✅ Blog başarıyla oluşturuldu!
   
   📊 İstatistikler:
     Kelime: 1,245
     Okunabilirlik: 65/100
     Okuma Süresi: ~6 dakika
   
   📁 Dosyalar:
     ✓ output/2025-12-28/blog.md
     ✓ output/2025-12-28/blog.html
     ✓ output/2025-12-28/blog.docx
   ```

---

## 📁 Proje Yapısı

```
otonom_blog_yazari/
├── main.py              # Ana uygulama
├── cli/                 # Terminal UI
│   ├── ui.py           # Rich bileşenleri
│   └── menu.py         # İnteraktif menüler
├── core/                # AI çekirdeği
│   ├── config.py       # Yapılandırma
│   ├── agents.py       # AI ajanları
│   ├── tasks.py        # Görevler
│   └── crew.py         # Orkestrasyon
├── export/              # Format dönüştürücüler
│   └── formats.py      # MD, HTML, DOCX, PDF
├── utils/               # Yardımcılar
│   ├── storage.py      # Blog yönetimi
│   ├── analytics.py    # SEO analiz
│   └── batch.py        # Toplu işlem
├── output/              # Oluşturulan bloglar
├── requirements.txt     # Bağımlılıklar
└── .env                # API anahtarları
```

---

## 🛠️ Teknoloji Stack

### Backend
- **CrewAI** 0.80.0 - Multi-agent orchestration
- **LangChain** - LLM entegrasyonu
- **DeepSeek API** - Dil modeli

### UI
- **Rich** 13.7.0 - Terminal UI
- **Questionary** 2.1.1 - İnteraktif menü

### Export
- **markdown2** - HTML dönüştürme
- **python-docx** - Word export
- **weasyprint** - PDF export (opsiyonel)

### Analytics
- **textstat** - Okunabilirlik analizi

---

## 📊 Örnek Çıktı

### Markdown
```markdown
# Python ile Web Scraping

## Giriş
Web scraping, internet üzerindeki...

## Temel Kavramlar
### BeautifulSoup
...
```

### HTML
Tarayıcıda görüntülenebilir, profesyonel stil.

### Word (DOCX)
- ✅ Renkli başlıklar (Mavi, Yeşil, Gri)
- ✅ Kod blokları (gri arka plan)
- ✅ Profesyonel düzen
- ✅ Footer metadata

---

## 🎯 Kullanım Senaryoları

### Teknik Blog Yazarları
```bash
# Konu: "Docker ile Mikroservis Mimarisi"
# Uzunluk: Uzun (1500+)
# Ton: Teknik
# Dil: Türkçe
```

### İçerik Üreticileri
```bash
# Konu: "Yapay Zeka Trendleri 2025"
# Uzunluk: Orta (800-1500)
# Ton: Casual
# Dil: Türkçe
```

### Eğitim Materyali
```bash
# Konu: "Python Başlangıç Rehberi"
# Uzunluk: Uzun (1500+)
# Ton: Formal
# Dil: Türkçe
```

---

## ⚙️ Yapılandırma

### .env Dosyası

```env
DEEPSEEK_API_KEY=your_api_key_here
```

### config.json (Opsiyonel)

```json
{
  "default_settings": {
    "length": "medium",
    "tone": "technical",
    "language": "tr",
    "formats": ["md", "html", "docx"]
  }
}
```

---

## 🔧 Sorun Giderme

### Problem: ModuleNotFoundError

**Çözüm:**
```bash
pip install -r requirements.txt
```

### Problem: API Key Hatası

**Çözüm:**
`.env` dosyasını kontrol edin:
```env
DEEPSEEK_API_KEY=sk-...
```

### Problem: PDF oluşturulmuyor

**Çözüm:**
WeasyPrint Windows'ta GTK kütüphaneleri gerektirir.

**Alternatif:**
1. HTML dosyasını tarayıcıda açın
2. `Ctrl + P` → "PDF olarak kaydet"

---

## 📈 Performans

- **Araştırma:** ~2 dakika
- **Yazma:** ~2 dakika
- **Export:** ~5 saniye
- **Toplam:** ~4-5 dakika

---

## 🤝 Katkıda Bulunma

1. Fork edin
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Commit edin (`git commit -m 'Add amazing feature'`)
4. Push edin (`git push origin feature/amazing-feature`)
5. Pull Request açın

---

## 📝 Lisans

MIT License - Detaylar için [LICENSE](LICENSE) dosyasına bakın.

---

## 👨‍💻 Geliştirici

**Emre**

---

## 🙏 Teşekkürler

- [CrewAI](https://github.com/joaomdmoura/crewAI) - Multi-agent framework
- [DeepSeek](https://platform.deepseek.com) - LLM API
- [Rich](https://github.com/Textualize/rich) - Terminal UI

---

## 📞 İletişim

Sorularınız için [issue](https://github.com/kullaniciadi/otonom-blog-yazari/issues) açabilirsiniz.

---

**⭐ Projeyi beğendiyseniz yıldız vermeyi unutmayın!**
