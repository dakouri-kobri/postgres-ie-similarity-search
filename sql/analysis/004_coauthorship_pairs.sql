SELECT
    p1.title AS paper_title,
    p2.title AS co_author_paper_title
FROM arxiv_papers AS p1
JOIN arxiv_papers AS p2
    ON p1.id <> p2.id
WHERE p2.authors LIKE CONCAT('%', p1.submitter, '%')
ORDER BY paper_title ASC, co_author_paper_title ASC;