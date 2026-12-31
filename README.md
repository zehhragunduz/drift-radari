# Drift Radarı

Metin sınıflandırma modelinizin ne zaman eskidiğini, etiketli veri istemeden haber veren prototip.

![Eğitim dönemine göre drift](outputs/figures/06_drift_egitime_gore.png)

**Zehra Gündüz** · Fırat Üniversitesi, Doğal Dil İşleme dersi projesi (2026–2027 Güz)

HuffPost haber başlık ve özetlerinde 2012–2022 arasında kelime kullanımının dönemsel değişimi (drift) ölçülmüş ve bu değişimin, eski veriyle eğitilen bir konu sınıflandırıcısının başarısını nasıl etkilediği incelenmiştir. Eğitim döneminde 0,75 olan macro-F1, sonraki yıllarda 0,55–0,70 aralığına düşmektedir; güncel veriyle yeniden eğitim ise 2019–2022 başarısını 0,637'den 0,727'ye çıkarmaktadır.

---

## 1. Veri seti

| Alan | Değer |
|---|---|
| Ad | News Category Dataset v3 (R. Misra) |
| Bağlantı | https://www.kaggle.com/datasets/rmisra/news-category-dataset |
| Lisans | **CC BY 4.0** (atıf zorunlu: R. Misra, "News Category Dataset", arXiv:2209.11429, 2022) |
| Erişim tarihi | 06.11.2026 |
| Dil | İngilizce |
| Büyüklük | 209.527 kayıt, 6 sütun, 42 kategori, 28.01.2012–23.09.2022 |
| Dosya | `News_Category_Dataset_v3.json` |
| SHA-256 | `2cfc51fa4a82a96ecbe251fa383737aa1dea2e0a517f61dece633fcc25a4a065` |
| Kişisel veri | `authors` (yazar adları) → Silver katmanında tuzlu SHA-256 ile maskelenir |

**Ham veri bu depoda bulunmaz.** Kaggle'dan indirip `data/raw/` klasörüne koyun. İndirilen dosyanın doğru sürüm olduğunu yukarıdaki SHA-256 değeriyle `01_bronze` doğrular.

## 2. Klasör yapısı

```
drift-radari/
├── README.md                 bu dosya
├── app.py                    tanıtım sitesi + canlı demo (Streamlit giriş noktası)
├── sayfalar/                 tanitim.py (ana sayfa), demo.py (canlı ürün paneli)
├── site_stil.py              tanıtım sitesinin teması ve animasyonları
├── drift_radari.py           Drift Radarı çekirdek modülü
├── stil.py                   arayüz teması ve animasyonlu bileşenler
├── veri_sozlugu.md           tüm tabloların veri sözlüğü
├── requirements.txt          sabit paket sürümleri
├── data/                     (depoda yok; çalıştırınca oluşur)
│   ├── raw/                  ham JSON buraya konur
│   ├── ddi37.duckdb          veri ambarı
│   └── tuz.txt               maskeleme tuzu (gizli)
├── notebooks/                01–08, sırayla çalıştırılır
├── sql/
│   ├── 01_ddl.sql            yıldız şeması (CREATE TABLE)
│   ├── 02_load.sql           Silver → yıldız şeması yükleme
│   ├── 03_gold_terms.sql     dönem × terim frekans tablosu
│   └── queries/              5 analitik sorgu (s1–s5)
└── outputs/
    ├── figures/              12 grafik (00: ETL akış şeması)
    ├── tables/               sonuç tabloları (CSV)
    └── models/               model_LR.joblib, model_SVC.joblib
```

## 3. Kurulum

Python 3.13 ile test edilmiştir.

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows   (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

## 4. Çalıştırma

1. Ham JSON dosyasını `data/raw/` klasörüne koyun.
2. `notebooks/` içindeki notebook'ları **01'den 08'e sırayla** açın; her birinde *Restart* → *Run All*. Bir notebook bitmeden diğerine geçmeyin (DuckDB dosyasına aynı anda tek yazıcı bağlanabilir).
3. Toplam süre yaklaşık 10 dakikadır; en uzunu `06_model` (~3 dk).

| Notebook | Ne yapar | Başlıca çıktılar |
|---|---|---|
| `01_bronze` | Ham JSON'u değiştirmeden yükler, SHA-256 ve yükleme kaydı tutar | `bronze_news`, `ingestion_log` |
| `02_silver` | Temizleme, link bazlı tekilleştirme, maskeleme, kategori eşleme, dönem | `silver_news`, `kategori_esleme`, `data/tuz.txt` |
| `03_eda` | Eksik değerler, sınıf ve uzunluk dağılımı, IQR aykırı analizi, veri sözlüğü | grafik 01–04, `eksik_degerler.csv`, `veri_sozlugu_silver.csv` |
| `04_gold` | Yıldız şeması, Gold terim tablosu, 5 SQL sorgusu | `fact_article`, `dim_*`, `gold_term_period`, `s1–s5*.csv` |
| `05_drift` | Jensen–Shannon drift, gürültü tabanı, dönem TF-IDF, log-odds, ablation | grafik 05–07, `drift_*.csv`, `gold_drift` |
| `06_model` | LR ve LinearSVC, zamansal test, rastgele/zamansal kıyas, ablation, Spearman, yeniden eğitim, zengin özellik deneyi | grafik 08–11, `model_*.csv`, model dosyaları |
| `07_hata_demo` | 12 hata + 3 başarı vakası, Drift Radarı demo fonksiyonu | `hata_analizi_12_ornek.csv`, `drift_radari_yillik.csv` |
| `08_deney_tablosu` | Bütün deney sonuçlarını tek tabloda toplar | `deney_tablosu.csv` |

## 5. Ürün demosu: Drift Radarı

Notebook'lar çalıştırıldıktan sonra terminalde:

```bash
streamlit run app.py
```

Tarayıcıda önce **tanıtım sitesi** açılır (sorun, çözüm, kanıtlar, pilot teklifi); “Canlı demo” düğmesi ürün paneline geçer. Panelde dört sekme vardır: **Canlı izleme** (arşivden bir yıl veya kendi haberlerinizi seçip radarı çalıştırma), **Zaman çizelgesi** (yıllara göre alarm ve gerçek başarı), **Tek haber analizi** (bir başlığın kategorisi ve tahmini yapan kelimeler), **Yeniden eğitimin değeri**. Ürün çekirdeği `drift_radari.py` modülündedir.

## 6. Tekrar üretilebilirlik ve sızıntı önlemleri

- Sabit tohum: Python tarafında `SEED = 42`, DuckDB tarafında `setseed(0.42)`.
- Paket sürümleri `requirements.txt` içinde sabitlenmiştir.
- Metin normalizasyonu her yerde aynıdır: küçük harf, aksan kaldırma (é → e; SQL'de `strip_accents`, scikit-learn'de `strip_accents="unicode"`), İngilizce stopword listesi.
- Tekilleştirmede sıralama deterministiktir (`tarih, baslik, ham_kategori, ozet`); aynı link ve tarihe sahip, kategorisi farklı 2 kayıt nedeniyle eklenmiştir.
- TF-IDF yalnız eğitim verisinde öğrenilir (`Pipeline`); C parametresi eğitim döneminden ayrılan validasyonla seçilir; test zamanda eğitimden sonradır; eğitimde birebir aynısı olan test metinleri çıkarılır (bulunan: 0).

## 7. Temel sonuçlar

| Bulgu | Değer |
|---|---|
| Gürültü tabanı (aynı dönemden iki örneklem) | JS = 0,113 |
| Eğitim dönemine göre drift, 2019–2022 | JS = 0,408 (≈3,6×) |
| Macro-F1: eğitim içi → test yılları (LR) | 0,753 → 0,550–0,694 |
| Rastgele bölme / zamansal bölme (LR) | 0,748 / 0,662 |
| Yıl düzeyinde drift–F1 ilişkisi | Spearman ρ = −0,29 (p = 0,54) |
| 2019–2022: eski veri / güncel veri (aynı boyut) / birikimli | 0,637 / 0,705 / 0,727 |
| 2019–2022: SVC kelime / kelime + karakter n-gram | 0,651 / 0,657 |
| Tüm deneyler | `outputs/tables/deney_tablosu.csv` (33 satır) |

## 8. Depoda bulunmayanlar

| Dosya | Neden |
|---|---|
| `data/raw/*.json` | Büyük dosya; kaynağından indirilmesi gerekir (bağlantı yukarıda) |
| `data/ddi37.duckdb` | `bronze_news` tablosu açık yazar adları içerir (kişisel veri); notebook'lar çalıştırılınca yeniden oluşur |
| `data/tuz.txt` | Maskeleme tuzudur; paylaşılırsa maskeleme geri çözülebilir. Yoksa `02_silver` yeni bir tuz üretir |
| `outputs/tables/test_tahminleri.csv` | Büyük dosya; `06_model` çalıştırılınca yeniden oluşur |
| `.venv/` | Sanal ortam; `requirements.txt` ile yeniden kurulur |

## 9. Yapay zekâ kullanımı

Kodun ve açıklamaların hazırlanmasında Claude (Anthropic) kullanılmıştır. Tüm kodu kendim çalıştırdım, çıktıları inceledim ve yorumladım.
