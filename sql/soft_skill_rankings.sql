-- Rank soft skills by how often they appear in eligible jobs.
SELECT
    job_soft_skills.skill AS skill,
    COUNT(*) AS postings,
    ROUND(COUNT(*) * 1.0 / (SELECT COUNT(*) FROM jobs), 4) AS share
FROM job_soft_skills
GROUP BY job_soft_skills.skill
ORDER BY postings DESC, skill ASC;
