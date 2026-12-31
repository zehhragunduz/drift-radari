-- Gold: dönem x terim frekans tablosu (SQL ile zaman agregasyonu)
CREATE OR REPLACE TABLE gold_term_period AS
WITH metinler AS (
    SELECT d.donem,
           regexp_replace(strip_accents(lower(coalesce(f.baslik, '') || ' ' || coalesce(f.ozet, ''))),
                          '[^a-z]+', ' ', 'g') AS temiz_metin   -- aksanlar kaldırılır (é → e), harf dışı her şey boşluk
    FROM fact_article f
    JOIN dim_date d ON f.date_key = d.date_key
),
terimler AS (
    SELECT donem, unnest(string_split(temiz_metin, ' ')) AS terim
    FROM metinler
)
SELECT donem, terim, COUNT(*) AS frekans
FROM terimler
WHERE length(terim) >= 3
  AND terim NOT IN (SELECT kelime FROM stopwords)
GROUP BY donem, terim;
