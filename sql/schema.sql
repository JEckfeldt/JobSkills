-- Eligible CS jobs and exploded skill rows used by the ranking queries.
DROP TABLE IF EXISTS job_soft_skills;
DROP TABLE IF EXISTS job_skills;
DROP TABLE IF EXISTS jobs;

CREATE TABLE jobs (
    job_id TEXT PRIMARY KEY,
    title TEXT,
    company TEXT,
    location TEXT,
    min_years REAL,
    skills TEXT,
    soft_skills TEXT,
    eligibility_reason TEXT,
    skill_group_id INTEGER,
    unified_title TEXT
);

CREATE TABLE job_skills (
    job_id TEXT NOT NULL,
    skill TEXT NOT NULL,
    category TEXT NOT NULL CHECK (category IN ('hard_skill', 'tool')),
    PRIMARY KEY (job_id, skill),
    FOREIGN KEY (job_id) REFERENCES jobs(job_id)
);

CREATE TABLE job_soft_skills (
    job_id TEXT NOT NULL,
    skill TEXT NOT NULL,
    PRIMARY KEY (job_id, skill),
    FOREIGN KEY (job_id) REFERENCES jobs(job_id)
);

CREATE INDEX idx_job_skills_category_skill ON job_skills(category, skill);
CREATE INDEX idx_job_soft_skills_skill ON job_soft_skills(skill);
