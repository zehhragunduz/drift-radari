-- S4 (zaman/kategori karşılaştırması): kararlı kategorilerin dönem içi payı
-- ve bir önceki döneme göre değişimi (pencere fonksiyonu LAG)
WITH donem_pay AS (
    SELECT d.donem, c.birlesik_kategori,
           100.0 * COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY d.donem) AS pay
    FROM fact_article f
    JOIN dim_date d     ON f.date_key = d.date_key
    JOIN dim_category c ON f.category_id = c.category_id
    GROUP BY d.donem, c.birlesik_kategori
)
SELECT p.donem, p.birlesik_kategori,
       ROUND(p.pay, 2) AS pay_yuzde,
       ROUND(p.pay - LAG(p.pay) OVER (PARTITION BY p.birlesik_kategori ORDER BY p.donem), 2)
           AS onceki_doneme_gore_degisim
FROM donem_pay p
WHERE p.birlesik_kategori IN (SELECT birlesik_kategori FROM dim_category WHERE is_stable)
ORDER BY p.birlesik_kategori, p.donem
