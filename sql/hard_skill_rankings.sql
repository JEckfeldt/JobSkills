-- Rank hard skills by how often they appear in eligible jobs.
SELECT
    job_skills.skill AS skill,
    COUNT(*) AS postings,
    ROUND(COUNT(*) * 1.0 / (SELECT COUNT(*) FROM jobs), 4) AS share
FROM job_skills
WHERE job_skills.category = 'hard_skill'
GROUP BY job_skills.skill
ORDER BY postings DESC, skill ASC;
