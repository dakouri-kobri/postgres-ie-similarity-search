SELECT id, title, categories
FROM arxiv_papers
WHERE categories LIKE '%cs.AI%'
ORDER BY title ASC;