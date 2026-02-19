# 📡 TelekomAI

**AI Destekli Telekomünikasyon Altyapı Erişilebilirlik Analiz Sistemi**

Müşteri konumuna göre fiber kablo ve baz istasyonu yakınlık analizini yapay zeka ile otomatik gerçekleştiren, sonuçları manuel GIS tespitiyle karşılaştıran bir bitirme projesi.

## 🚀 Özellikler

- **🧠 AI Chatbot**: Doğal dil ile sorgulama (Groq + DeepSeek)
- **🗺️ Mekansal Analiz**: Shapely ile Point-to-Line/Point mesafe hesaplama
- **📍 Geocoding**: Adres → Koordinat dönüşümü (Nominatim)
- **💾 HDF5 Veri Deposu**: Hızlı mekansal veri erişimi
- **📊 Karşılaştırma Analizi**: AI vs Manuel GIS (Cohen's Kappa, F1 Score)
- **🌐 Herkese Açık**: Render üzerinde ücretsiz deploy

## 📁 Proje Yapısı

```
TelekomAI/
├── backend/              # FastAPI sunucu
│   ├── app/
│   │   ├── main.py       # Uygulama giriş noktası
│   │   ├── config.py     # Konfigürasyon
│   │   ├── api/routes/   # API endpoint'leri
│   │   ├── core/         # Geocoder, Spatial Analyzer, LLM
│   │   ├── data/         # HDF5 manager, demo veri
│   │   └── models/       # Pydantic şemaları
│   └── requirements.txt
├── frontend/             # Streamlit arayüz
│   ├── app.py            # Ana uygulama
│   └── components/       # Harita, Chat, Sonuçlar
├── analysis/             # Karşılaştırma analizi
│   ├── comparison.py     # AI vs Manuel GIS
│   └── metrics.py        # Akademik metrikler
├── docker-compose.yml
└── README.md
```

## ⚡ Hızlı Başlangıç

### 1. Repoyu klonla
```bash
git clone https://github.com/YOUR_USERNAME/TelekomAI.git
cd TelekomAI
```

### 2. API anahtarlarını ayarla
```bash
cp .env.example .env
# .env dosyasını düzenleyip GROQ_API_KEY ve/veya DEEPSEEK_API_KEY girin
```

**Ücretsiz API anahtarı almak için:**
- Groq: https://console.groq.com
- DeepSeek: https://platform.deepseek.com

### 3. Backend'i başlat
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 4. Frontend'i başlat (yeni terminal)
```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py
```

### 5. Docker ile çalıştır (alternatif)
```bash
docker-compose up --build
```

## 🌐 Deploy (Render)

1. GitHub'a push edin
2. [render.com](https://render.com) hesabı oluşturun
3. "New Web Service" → GitHub reponuzu bağlayın
4. Backend ve Frontend için ayrı servisler oluşturun
5. Environment variables'a API anahtarlarını ekleyin

## 🛠️ Teknolojiler

| Bileşen | Teknoloji |
|---------|-----------|
| Backend | FastAPI, Python 3.12 |
| Frontend | Streamlit, Folium |
| LLM | Groq (Llama 3.3), DeepSeek |
| Mekansal | Shapely, PyProj, Geopy |
| Veri | HDF5 (h5py), NumPy |
| Deploy | Docker, Render |

## 📝 Lisans

Bu proje bir bitirme projesi kapsamında geliştirilmiştir.
