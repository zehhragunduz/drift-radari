-- S2 (sınıf dağılımı): kategorilerin toplam içindeki payı ve kümülatif payı
SELECT c.birlesik_kategori,
       COUNT(*) AS haber_sayisi,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS pay_yuzde,
       ROUND(100.0 * SUM(COUNT(*)) OVER (ORDER BY COUNT(*) DESC)
             / SUM(COUNT(*)) OVER (), 2) AS kumulatif_pay_yuzde
FROM fact_article f
JOIN dim_category c ON f.category_id = c.category_id
GROUP BY c.birlesik_kategori
ORDER BY haber_sayisi DESC
