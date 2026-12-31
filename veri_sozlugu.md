# Veri Sözlüğü — DDI-37

Tüm tablolar `data/ddi37.duckdb` veri ambarındadır. Katmanlar: **Bronze** (ham) → **Silver** (temiz) → **Gold** (yıldız şeması ve analiz tabloları).

## Bronze

### `bronze_news` — ham veri, değiştirilmeden (209.527 satır)
| Sütun | Tip | Açıklama |
|---|---|---|
| link | VARCHAR | Haberin URL'si |
| headline | VARCHAR | Başlık |
| category | VARCHAR | Kaynaktaki kategori (42 değer) |
| short_description | VARCHAR | Kısa özet (boş olabilir) |
| authors | VARCHAR | Yazar adları — **kişisel veri**, bu tablo teslim edilmez |
| date | VARCHAR | Yayın tarihi, metin olarak (YYYY-AA-GG) |
| _kaynak_dosya | VARCHAR | Satırın geldiği dosya adı (soy ağacı) |
| _yuklenme_zamani | TIMESTAMP | Yükleme zamanı (soy ağacı) |

### `ingestion_log` — yükleme kaydı
| Sütun | Tip | Açıklama |
|---|---|---|
| dosya | VARCHAR | Yüklenen dosya |
| sha256 | VARCHAR | Dosyanın SHA-256 özeti |
| boyut_bayt | BIGINT | Dosya boyutu |
| satir_sayisi | BIGINT | Yüklenen satır sayısı |
| kaynak_url | VARCHAR | Veri kaynağı bağlantısı |
| lisans | VARCHAR | Lisans (CC BY 4.0) |
| erisim_tarihi | DATE | Kaynağa erişim tarihi |
| yuklenme_zamani | TIMESTAMP | Kaydın oluşturulma zamanı |

## Silver

### `silver_news` — temizlenmiş veri (209.481 satır)
| Sütun | Tip | Açıklama |
|---|---|---|
| article_id | BIGINT | Tekil anahtar (tarih ve link sırasına göre) |
| link | VARCHAR | URL; tekilleştirme anahtarı |
| baslik | VARCHAR | Kırpılmış başlık, boşsa NULL |
| ozet | VARCHAR | Kırpılmış özet, boşsa NULL |
| ham_kategori | VARCHAR | Kaynaktaki kategori (42 değer) |
| birlesik_kategori | VARCHAR | Eşleme sonrası kategori (32 değer) |
| author_id | VARCHAR | Yazar adının tuzlu SHA-256 özeti, ilk 16 karakter |
| tarih | DATE | Yayın tarihi |
| yil | BIGINT | Yayın yılı |
| donem | VARCHAR | Analiz dönemi: 2012 … 2018, 2019-2022 |
| ozet_bos | BOOLEAN | Özet boş mu |
| yazar_bos | BOOLEAN | Yazar bilgisi boş mu |
| dis_kaynak | BOOLEAN | Link başka bir siteden alıntı içeriğe mi işaret ediyor |

### `kategori_esleme` — 42 → 32 kategori eşlemesi
| Sütun | Tip | Açıklama |
|---|---|---|
| ham_kategori | VARCHAR | Kaynaktaki kategori |
| birlesik_kategori | VARCHAR | Birleştirilmiş kategori (ör. WORLDPOST → WORLD NEWS) |

## Gold — yıldız şeması

### `fact_article` — olgu tablosu (209.481 satır)
| Sütun | Tip | Açıklama |
|---|---|---|
| article_id | BIGINT, PK | Haber kimliği |
| date_key | INTEGER, FK → dim_date | Tarih anahtarı (YYYYMMDD) |
| category_id | INTEGER, FK → dim_category | Kategori anahtarı |
| author_id | VARCHAR, FK → dim_author | Maskelenmiş yazar; yoksa NULL |
| baslik | VARCHAR | Başlık |
| ozet | VARCHAR | Özet |
| kelime_sayisi | INTEGER | Başlık + özet kelime sayısı |
| ozet_bos | BOOLEAN | Özet boş mu |
| dis_kaynak | BOOLEAN | Dış kaynaklı içerik mi |

### `dim_date` — tarih boyutu (3.890 satır)
| Sütun | Tip | Açıklama |
|---|---|---|
| date_key | INTEGER, PK | YYYYMMDD |
| tarih | DATE | Tarih |
| yil, ceyrek, ay | INTEGER | Yıl, çeyrek, ay |
| donem | VARCHAR | Analiz dönemi |

### `dim_category` — kategori boyutu (42 satır)
| Sütun | Tip | Açıklama |
|---|---|---|
| category_id | INTEGER, PK | Kategori kimliği |
| ham_kategori | VARCHAR | Kaynaktaki kategori |
| birlesik_kategori | VARCHAR | Birleştirilmiş kategori |
| is_stable | BOOLEAN | 2014 sonrası her dönemde ≥100 haber (6 kategori: COMEDY, CRIME, ENTERTAINMENT, POLITICS, SPORTS, WORLD NEWS) |

### `dim_author` — yazar boyutu (29.165 satır)
| Sütun | Tip | Açıklama |
|---|---|---|
| author_id | VARCHAR, PK | Maskelenmiş yazar kimliği |
| haber_sayisi | INTEGER | Yazarın haber sayısı |

## Gold — analiz tabloları

### `stopwords`
| Sütun | Tip | Açıklama |
|---|---|---|
| kelime | VARCHAR | scikit-learn İngilizce stopword listesi (318 kelime) |

### `gold_term_period` — dönem × terim frekansları (259.447 satır)
| Sütun | Tip | Açıklama |
|---|---|---|
| donem | VARCHAR | Analiz dönemi |
| terim | VARCHAR | Küçük harfli, ≥3 harfli, stopword olmayan kelime |
| frekans | BIGINT | Dönemdeki geçiş sayısı |

### `gold_drift` — dönem çiftleri arası drift (64 satır)
| Sütun | Tip | Açıklama |
|---|---|---|
| donem_a, donem_b | VARCHAR | Karşılaştırılan dönemler |
| js | DOUBLE | Jensen–Shannon uzaklığı (taban 2; 0 = aynı, 1 = tamamen farklı) |
