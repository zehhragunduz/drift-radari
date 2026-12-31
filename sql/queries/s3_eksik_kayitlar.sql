-- S3 (eksik kayıtlar): her dönemde özeti boş, yazarı boş ve dış kaynaklı haber oranı
SELECT d.donem,
       COUNT(*) AS haber_sayisi,
       ROUND(100.0 * AVG(f.ozet_bos::INT), 2)               AS ozet_bos_yuzde,
       ROUND(100.0 * AVG((f.author_id IS NULL)::INT), 2)    AS yazar_bos_yuzde,
       ROUND(100.0 * AVG(f.dis_kaynak::INT), 2)             AS dis_kaynak_yuzde
FROM fact_article f
JOIN dim_date d ON f.date_key = d.date_key
GROUP BY d.donem
ORDER BY d.donem
