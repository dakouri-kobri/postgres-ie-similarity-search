SELECT id, title, embedding
FROM arxiv_papers
WHERE embedding IS NOT NULL
LIMIT 3;