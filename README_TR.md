# Spam Email Detector - TensorFlow ile LSTM Kullanarak

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange)
![License](https://img.shields.io/badge/license-MIT-green)
![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)

TensorFlow/Keras ve LSTM (Long Short-Term Memory) sinir ağları kullanarak geliştirilmiş derin öğrenme tabanlı spam e-posta tespit sistemi.

[English](README.md) | **Türkçe**

## Özellikler

- **LSTM Sinir Ağı**: Üstün metin sınıflandırma için Bidirectional LSTM mimarisi
- **Yüksek Doğruluk**: SMS Spam Collection veri setinde %98+ doğruluk
- **Kullanımı Kolay**: Eğitim ve tahmin için basit API
- **Görselleştirme**: Otomatik eğitim metrikleri, confusion matrix ve kelime bulutları
- **İnteraktif Mod**: Kendi metninizle modeli gerçek zamanlı test edin

## Demo Sonuçları

<table>
  <tr>
    <td><img src="assets/confusion_matrix.png" alt="Confusion Matrix" width="300"/></td>
    <td><img src="assets/training_history.png" alt="Training History" width="300"/></td>
  </tr>
  <tr>
    <td colspan="2"><img src="assets/wordclouds.png" alt="Word Clouds" width="600"/></td>
  </tr>
</table>

## Kurulum

### 1. Repository'yi Klonla

```bash
git clone https://github.com/Future707/spam-email-detector.git
cd spam-email-detector
```

### 2. Virtual Environment Oluştur (Önerilen)

```bash
python -m venv venv
source venv/bin/activate  # Windows'ta: venv\Scripts\activate
```

### 3. Bağımlılıkları Yükle

```bash
pip install -r requirements.txt
```

### 4. NLTK Verisini İndir

```bash
python -c "import nltk; nltk.download('stopwords')"
```

## Hızlı Başlangıç

### Seçenek 1: Otomatik Kurulum (Önerilen)

Her şeyi tek komutla çalıştır:

```bash
python download_dataset.py
cd examples
python quick_start.py
```

Bu komutlar:
- Veri setini indirir
- Modeli eğitir (~5-10 dakika)
- Görselleştirmeler oluşturur
- Tahmin testleri yapar
- İnteraktif moda geçer

### Seçenek 2: Adım Adım

#### Adım 1: Veri Setini İndir

```bash
python download_dataset.py
```

Veya manuel olarak [Kaggle SMS Spam Collection](https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset)'dan indir ve `spam.csv` olarak kaydet.

#### Adım 2: Modeli Eğit

```bash
python spam_detector.py
```

Bu komut oluşturur:
- `spam_detector_model.h5` - Eğitilmiş model
- `training_history.png` - Eğitim metrikleri
- `confusion_matrix.png` - Performans görselleştirmesi
- `wordclouds.png` - Kelime sıklığı görselleştirmesi

#### Adım 3: Modeli Kullan

```bash
cd examples
python use_model.py
```

## Kullanım

### Temel Kullanım

```python
from spam_detector import SpamEmailDetector

# Detector'ı başlat
detector = SpamEmailDetector()

# Veri setini yükle ve eğit
df = detector.load_data('spam.csv')
df = detector.preprocess_data(df)

X = detector.prepare_sequences(df['cleaned_text'].values)
y = df['label'].values

# Model oluştur ve eğit
detector.build_model()
detector.train(X_train, y_train, X_val, y_val)

# Modeli kaydet
detector.save_model('modelim.h5')
```

### Tahmin

```python
from spam_detector import SpamEmailDetector

# Eğitilmiş modeli yükle
detector = SpamEmailDetector()

# Tokenizer'ı başlatmak için veri setini yükle
df = detector.load_data('spam.csv')
df = detector.preprocess_data(df)
detector.prepare_sequences(df['cleaned_text'].values)

# Modeli yükle
detector.load_model('spam_detector_model.h5')

# Tahmin yap
email = "Tebrikler! 1000 TL kazandınız!"
etiket, güven = detector.predict(email)
print(f"{etiket} - {güven:.2%}")
# Çıktı: SPAM - 99.87%
```

## Örnekler

`examples/` klasöründe daha fazla kullanım örneği:

- `quick_start.py` - Tek scriptte tam pipeline
- `use_model.py` - Eğitilmiş modeli yükle ve interaktif mod
- `example_usage.py` - Çeşitli kullanım senaryoları

## Model Mimarisi

```
Girdi (Metin)
    ↓
Embedding Katmanı (128 boyut)
    ↓
Bidirectional LSTM (64 ünite)
    ↓
Dropout (0.5)
    ↓
Global Max Pooling
    ↓
Dense Katman (64 ünite, ReLU)
    ↓
Dropout (0.5)
    ↓
Dense Katman (32 ünite, ReLU)
    ↓
Dropout (0.3)
    ↓
Çıktı Katmanı (1 ünite, Sigmoid)
```

## Performans

SMS Spam Collection veri setinde tipik sonuçlar:

- **Doğruluk**: %98.5
- **Precision**: %98.2
- **Recall**: %96.8
- **F1-Score**: %97.5

## Proje Yapısı

```
spam-email-detector/
│
├── spam_detector.py          # Ana detector sınıfı
├── download_dataset.py       # Veri seti indirici
├── requirements.txt          # Python bağımlılıkları
├── .gitignore               # Git ignore kuralları
├── README.md                # İngilizce döküman
├── README_TR.md             # Bu dosya
│
├── examples/                # Kullanım örnekleri
│   ├── quick_start.py       # Tam pipeline
│   ├── use_model.py         # İnteraktif tahmin
│   └── example_usage.py     # Çeşitli örnekler
│
├── assets/                  # Görselleştirmeler
│   ├── confusion_matrix.png
│   ├── training_history.png
│   └── wordclouds.png
│
└── docs/                    # Dökümanlar
    ├── API.md               # API referansı
    └── DEPLOYMENT.md        # Deployment rehberi
```

## Gereksinimler

- Python 3.8+
- TensorFlow 2.x
- NumPy
- Pandas
- Matplotlib
- Seaborn
- scikit-learn
- NLTK
- WordCloud

Detaylı versiyonlar için `requirements.txt` dosyasına bakın.

## Katkıda Bulunma

Katkılar memnuniyetle karşılanır! Lütfen Pull Request göndermekten çekinmeyin.

1. Repository'yi fork edin
2. Feature branch'inizi oluşturun (`git checkout -b feature/HarikaOzellik`)
3. Değişikliklerinizi commit edin (`git commit -m 'Harika özellik eklendi'`)
4. Branch'inizi push edin (`git push origin feature/HarikaOzellik`)
5. Pull Request açın

Detaylı bilgi için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasına bakın.

## Lisans

Bu proje MIT Lisansı ile lisanslanmıştır - detaylar için [LICENSE](LICENSE) dosyasına bakın.

## Teşekkürler

- SMS Spam Collection veri seti için UCI Machine Learning Repository
- Mükemmel derin öğrenme framework'ü için TensorFlow ve Keras ekipleri
- Çeşitli araç ve kütüphaneler için açık kaynak topluluğu

## Yazar

**Nuh Hurmanlı**
- GitHub: [@Future707](https://github.com/Future707)
- Email: 2004nuh@gmail.com

## Alıntı

Bu projeyi araştırmanızda veya çalışmanızda kullanırsanız, lütfen şu şekilde alıntılayın:

```bibtex
@software{spam_detector_2024,
  author = {Nuh Hurmanlı},
  title = {TensorFlow ile Spam Email Detector},
  year = {2024},
  url = {https://github.com/Future707/spam-email-detector}
}
```

---

⭐ Bu projeyi faydalı bulduysanız, lütfen yıldız vermeyi düşünün!

## Yardım ve Destek

- **Issues**: [GitHub Issues](https://github.com/Future707/spam-email-detector/issues)
- **Tartışmalar**: [GitHub Discussions](https://github.com/Future707/spam-email-detector/discussions)
- **Detaylı Kurulum**: [SETUP.md](SETUP.md)
- **API Dökümanları**: [docs/API.md](docs/API.md)
- **Deployment**: [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)
