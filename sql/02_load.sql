-- Boyutlar önce, olgu tablosu en son yüklenir (yabancı anahtar sırası)
INSERT INTO dim_date
SELECT DISTINCT
    CAST(strftime(tarih, '%Y%m%d') AS INTEGER) AS date_key,
    tarih, yil, quarter(tarih), month(tarih), donem
FROM silver_news;

INSERT INTO dim_category
WITH donem_sayilari AS (
    SELECT birlesik_kategori, donem, COUNT(*) AS adet
    FROM silver_news
    WHERE yil >= 2014
    GROUP BY ALL
),
kararli AS (
    SELECT birlesik_kategori
    FROM donem_sayilari
    GROUP BY birlesik_kategori
    HAVING COUNT(*) = (SELECT COUNT(DISTINCT donem) FROM silver_news WHERE yil >= 2014)
       AND MIN(adet) >= 100
)
SELECT
    ROW_NUMBER() OVER (ORDER BY k.ham_kategori) AS category_id,
    k.ham_kategori,
    k.birlesik_kategori,
    k.birlesik_kategori IN (SELECT birlesik_kategori FROM kararli) AS is_stable
FROM kategori_esleme k;

INSERT INTO dim_author
SELECT author_id, COUNT(*)
FROM silver_news
WHERE author_id IS NOT NULL
GROUP BY author_id;

INSERT INTO fact_article
SELECT
    s.article_id,
    CAST(strftime(s.tarih, '%Y%m%d') AS INTEGER),
    c.category_id,
    s.author_id,
    s.baslik,
    s.ozet,
    len(string_split(trim(coalesce(s.baslik, '') || ' ' || coalesce(s.ozet, '')), ' ')),
    s.ozet_bos,
    s.dis_kaynak
FROM silver_news s
JOIN dim_category c ON s.ham_kategori = c.ham_kategori;
