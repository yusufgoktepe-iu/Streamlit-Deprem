# Dünya Deprem Analizi

Dünya çapında deprem verilerini görselleştiren ve analiz eden interaktif bir Streamlit uygulaması.

## Özellikler

- 🗺️ **İnteraktif Harita**: PyDeck kullanarak deprem konumlarını görselleştir
- 📊 **Dinamik Filtreleme**: Yıl, Magnitude ve Kıta'ya göre depremleri filtrele
- 🌍 **Kıta Bazlı Gruplama**: Depremler 6 kıta'ya göre organize edilmiştir (Antarktika hariç)
- 📈 **Renk Skalası**: Magnitude seviyesine göre renkli gösterim
  - Açık mavi: < 4.0 (düşük etki)
  - Mavi: 4.0 - 4.9 (hafif)
  - Sarı: 5.0 - 5.9 (dikkat)
  - Turuncu: 6.0 - 6.9 (şiddetli)
  - Kırmızı: ≥ 7.0 (yıkıcı)
- 📋 **Veri Görüntüleme**: Filtrelenen depremlerin detaylı tablosunu gör

## Kurulum

1. **Python 3.8 veya üstü gereklidir**

2. **Gereksinimleri yükle:**
```bash
pip install -r requirements.txt
```

## Kullanım

Uygulamayı başlatmak için:

```bash
streamlit run app.py
```

Tarayıcı otomatik olarak açılacak (genellikle `http://localhost:8501`)

## Veri

- **Dosya**: `data/data.csv`
- **İçerik**: Tarih, saat, bölge, magnitude, derinlik, koordinatlar ve diğer deprem bilgileri
- **Dönem**: 2016-2024 yılı deprem verileri

### Veri Kaynağı

Bu proje, Kaggle'dan alınan deprem verilerini kullanmaktadır:

- **Dataset**: [Earthquakes Dataset](https://www.kaggle.com/datasets/stealthtechnologies/earthquakes-dataset)
- **Yazar**: [stealthtechnologies](https://www.kaggle.com/stealthtechnologies)
- **Lisans**: Kaggle veri kullanım koşullarına tabi

Verinin kullanımı için Kaggle'ın [Veri Kullanım Politikası](https://www.kaggle.com/terms-and-conditions) ve [Topluluk Yönergeleri](https://www.kaggle.com/community-guidelines)ne uymanız gerekmektedir.

## Filtreler

- **Yıl Seç**: Analize dahil etmek istediğin yılı seç
- **Magnitude Aralığı**: En düşük ve en yüksek magnitude değerlerini belirle
- **Kıta Seç**: Belirli bir kıtadaki depremleri görüntüle veya tümünü gör

## Teknolojiler

- **Streamlit**: Web uygulaması framework'ü
- **Pandas**: Veri işleme ve analiz
- **Pydeck**: Harita görselleştirmesi
- **Python**: Programlama dili

## Notlar

- Uygulama, bölgeleri otomatik olarak 6 kıta'ya sınıflandırır
- Antarktika'daki depremleri filtreler hariç tutabilirsiniz
- Derinlik ve magnitude değerleri otomatik olarak temizlenir


