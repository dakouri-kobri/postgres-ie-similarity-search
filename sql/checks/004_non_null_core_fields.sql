SELECT
    COUNT(*) AS total_rows,
    COUNT(title) AS rows_with_title,
    COUNT(abstract) AS rows_with_abstract,
    COUNT(categories) AS rows_with_categories
FROM arxiv_papers;