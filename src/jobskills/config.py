"""Project paths, source files, candidate limits, and location defaults."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_RAW_DIR = PROJECT_ROOT / "data" / "raw"
DATA_INTERIM_DIR = PROJECT_ROOT / "data" / "interim"
DATA_PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATA_EXTERNAL_DIR = PROJECT_ROOT / "data" / "external"

# Built In is the only source used by the current pipeline.
BUILTIN_PARQUET_URL = "https://storage.stapply.ai/jobs/v1/builtin/jobs.parquet"
BUILTIN_RAW_FILENAME = "builtin_jobs.parquet"

# Interim slices keep 2026 rows for one region.
SOCAL_2026_FILENAME = "socal_2026_builtin.parquet"
SOCAL_2026_TITLES_FILENAME = "socal_2026_title_counts.csv"
US_2026_FILENAME = "us_2026_builtin.parquet"
US_2026_TITLES_FILENAME = "us_2026_title_counts.csv"

# Processed outputs. Southern California files keep the original names.
ELIGIBLE_JOBS_FILENAME = "eligible_cs_jobs.parquet"
SKILL_GROUPS_FILENAME = "skill_groups.csv"
HARD_SKILL_RANKINGS_FILENAME = "hard_skill_rankings.csv"
SOFT_SKILL_RANKINGS_FILENAME = "soft_skill_rankings.csv"
ELIGIBLE_JOBS_US_FILENAME = "eligible_cs_jobs_us.parquet"
SKILL_GROUPS_US_FILENAME = "skill_groups_us.csv"
HARD_SKILL_RANKINGS_US_FILENAME = "hard_skill_rankings_us.csv"
SOFT_SKILL_RANKINGS_US_FILENAME = "soft_skill_rankings_us.csv"
SQLITE_FILENAME = "jobskills.sqlite"
SQLITE_US_FILENAME = "jobskills_us.sqlite"
SQL_HARD_SKILL_RANKINGS_FILENAME = "sql_hard_skill_rankings.csv"
SQL_TOOL_RANKINGS_FILENAME = "sql_tool_rankings.csv"
SQL_SOFT_SKILL_RANKINGS_FILENAME = "sql_soft_skill_rankings.csv"
SQL_HARD_SKILL_RANKINGS_US_FILENAME = "sql_hard_skill_rankings_us.csv"
SQL_TOOL_RANKINGS_US_FILENAME = "sql_tool_rankings_us.csv"
SQL_SOFT_SKILL_RANKINGS_US_FILENAME = "sql_soft_skill_rankings_us.csv"
SQL_DIR = PROJECT_ROOT / "sql"

SUPPORTED_REGIONS = ("socal", "us")
DEFAULT_BUILD_REGION = "socal"
TARGET_YEAR = 2026

# Candidate profile used for eligibility.
CANDIDATE_MAX_BACHELOR_YEARS = 2
CANDIDATE_MAX_MASTER_YEARS = 0

# Southern California cities and labels. Ambiguous names such as Pasadena or
# Glendale are accepted only when the location also mentions California.
SOUTHERN_CALIFORNIA_TERMS = (
    "san diego",
    "chula vista",
    "oceanside",
    "escondido",
    "carlsbad",
    "el cajon",
    "san marcos",
    "encinitas",
    "la jolla",
    "la mesa",
    "national city",
    "poway",
    "santee",
    "vista",
    "del mar",
    "solana beach",
    "irvine",
    "anaheim",
    "santa ana",
    "huntington beach",
    "costa mesa",
    "newport beach",
    "orange county",
    "orange",
    "fullerton",
    "garden grove",
    "brea",
    "tustin",
    "buena park",
    "aliso viejo",
    "lake forest",
    "mission viejo",
    "laguna beach",
    "laguna niguel",
    "san clemente",
    "yorba linda",
    "fountain valley",
    "westminster",
    "cypress",
    "placentia",
    "los angeles",
    "long beach",
    "santa monica",
    "pasadena",
    "burbank",
    "glendale",
    "torrance",
    "culver city",
    "inglewood",
    "el segundo",
    "playa vista",
    "marina del rey",
    "beverly hills",
    "west hollywood",
    "hollywood",
    "hawthorne",
    "gardena",
    "carson",
    "cerritos",
    "lakewood",
    "downey",
    "whittier",
    "norwalk",
    "compton",
    "el monte",
    "pomona",
    "west covina",
    "city of industry",
    "diamond bar",
    "la mirada",
    "santa fe springs",
    "commerce",
    "calabasas",
    "woodland hills",
    "van nuys",
    "sherman oaks",
    "north hollywood",
    "studio city",
    "valencia",
    "santa clarita",
    "westlake village",
    "thousand oaks",
    "camarillo",
    "oxnard",
    "simi valley",
    "ventura",
    "ontario",
    "riverside",
    "san bernardino",
    "rancho cucamonga",
    "corona",
    "redlands",
    "fontana",
    "moreno valley",
    "temecula",
    "murrieta",
    "southern california",
    "socal",
)
