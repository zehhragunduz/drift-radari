-- Yıldız şeması: 1 olgu (fact) tablosu + 3 boyut (dimension) tablosu
-- Önce olgu tablosu silinir, çünkü boyutlara yabancı anahtarla bağlı
DROP TABLE IF EXISTS fact_article;
DROP TABLE IF EXISTS dim_date;
DROP TABLE IF EXISTS dim_category;
DROP TABLE IF EXISTS dim_author;

CREATE TABLE dim_date (
    date_key   INTEGER PRIMARY KEY,      -- YYYYMMDD, örn. 20220923
    tarih      DATE NOT NULL,
    yil        INTEGER NOT NULL,
    ceyrek     INTEGER NOT NULL,
    ay         INTEGER NOT NULL,
    donem      VARCHAR NOT NULL          -- 2012 ... 2018, 2019-2022
);

CREATE TABLE dim_category (
    category_id       INTEGER PRIMARY KEY,
    ham_kategori      VARCHAR NOT NULL,  -- kaynaktaki 42 etiket
    birlesik_kategori VARCHAR NOT NULL,  -- eşleme sonrası 32 etiket
    is_stable         BOOLEAN NOT NULL   -- 2014 sonrası her dönemde >= 100 haber
);

CREATE TABLE dim_author (
    author_id    VARCHAR PRIMARY KEY,    -- maskelenmiş yazar kimliği
    haber_sayisi INTEGER NOT NULL
);

CREATE TABLE fact_article (
    article_id    BIGINT PRIMARY KEY,
    date_key      INTEGER NOT NULL REFERENCES dim_date(date_key),
    category_id   INTEGER NOT NULL REFERENCES dim_category(category_id),
    author_id     VARCHAR REFERENCES dim_author(author_id),   -- yazarı olmayan haberde NULL
    baslik        VARCHAR,
    ozet          VARCHAR,
    kelime_sayisi INTEGER NOT NULL,
    ozet_bos      BOOLEAN NOT NULL,
    dis_kaynak    BOOLEAN NOT NULL
);
