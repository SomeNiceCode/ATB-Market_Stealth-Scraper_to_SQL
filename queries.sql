-- ==========================================================
-- УНИВЕРСАЛЬНЫЙ ПОИСК ТОВАРОВ
-- ==========================================================
-- Замени слово 'морозиво' на нужный товар (в нижнем регистре)
SELECT
    p.name AS 'Товар',
    sp.price AS 'Цена',
    sp.discount AS 'Скидка',
    s.city AS 'Город',
    s.address AS 'Магазин'
FROM store_products sp
JOIN products p ON sp.product_id = p.id
JOIN stores s ON sp.store_id = s.id
WHERE LOWER(p.name) LIKE LOWER('%морозиво%')
ORDER BY sp.price ASC;