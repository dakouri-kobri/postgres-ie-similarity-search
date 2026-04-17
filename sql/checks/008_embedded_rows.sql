SELECT COUNT(*) AS embedded_rows
FROM arxiv_papers
WHERE embedding IS NOT NULL;