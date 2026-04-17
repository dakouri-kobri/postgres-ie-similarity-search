SELECT categories, COUNT(*) AS paper_count
FROM arxiv_papers
GROUP BY categories
ORDER BY paper_count DESC
LIMIT 10;