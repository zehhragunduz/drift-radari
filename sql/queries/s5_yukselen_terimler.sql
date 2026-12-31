-- S5 (projeye özel): her dönemde, bir önceki döneme göre kullanımı en çok artan 5 terim
-- Göreli frekans: 10.000 terimde kaç kez geçtiği (dönem büyüklüğü farkını giderir)
WITH oran AS (
    SELECT donem, terim, frekans,
           10000.0 * frekans / SUM(frekans) OVER (PARTITION BY donem) AS on_binde
    FROM gold_term_period
),
degisim AS (
    SELECT donem, terim, frekans, on_binde,
           LAG(on_binde) OVER (PARTITION BY terim ORDER BY donem) AS onceki_on_binde
    FROM oran
)
SELECT donem, terim, frekans,
       ROUND(onceki_on_binde, 2) AS onceki_on_binde,
       ROUND(on_binde, 2)        AS on_binde,
       ROUND(on_binde - onceki_on_binde, 2) AS artis
FROM degisim
WHERE onceki_on_binde IS NOT NULL
  AND frekans >= 30
QUALIFY ROW_NUMBER() OVER (PARTITION BY donem ORDER BY on_binde - onceki_on_binde DESC) <= 5
ORDER BY donem, artis DESC
