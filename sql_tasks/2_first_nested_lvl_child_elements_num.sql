SELECT
    parent.id,
    parent.name,
    COUNT(child.id) AS first_level_children_count
FROM categories parent
LEFT JOIN categories child
    ON child.parent_category_id = parent.id
GROUP BY parent.id, parent.name
ORDER BY parent.id;

