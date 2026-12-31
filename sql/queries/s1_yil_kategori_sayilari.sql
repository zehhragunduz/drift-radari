-- S1 (grup sayıları): her yıl, her birleşik kategoride kaç haber var?
SELECT d.yil, c.birlesik_kategori, COUNT(*) AS haber_sayisi
FROM fact_article f
JOIN dim_date d     ON f.date_key = d.date_key
JOIN dim_category c ON f.category_id = c.category_id
GROUP BY d.yil, c.birlesik_kategori
ORDER BY d.yil, haber_sayisi DESC
