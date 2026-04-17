WITH target_paper AS (
    SELECT id, title, embedding
    FROM arxiv_papers
    WHERE title = 'Continuity in Information Algebras'
      AND embedding IS NOT NULL
    LIMIT 1
)
SELECT
    p.id,
    p.title,
    p.embedding <-> t.embedding AS euclidean_distance,
    p.embedding <=> t.embedding AS cosine_distance
FROM arxiv_papers AS p
CROSS JOIN target_paper AS t
WHERE p.id <> t.id
  AND p.embedding IS NOT NULL
ORDER BY euclidean_distance DESC
LIMIT 3;