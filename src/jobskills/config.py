"""Project defaults for the first collection pass."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_RAW_DIR = PROJECT_ROOT / "data" / "raw"
DATA_INTERIM_DIR = PROJECT_ROOT / "data" / "interim"
DATA_PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATA_EXTERNAL_DIR = PROJECT_ROOT / "data" / "external"

BUILTIN_PARQUET_URL = "https://storage.stapply.ai/jobs/v1/builtin/jobs.parquet"
BUILTIN_RAW_FILENAME = "builtin_jobs.parquet"
SOCAL_2026_FILENAME = "socal_2026_builtin.parquet"
SOCAL_2026_TITLES_FILENAME = "socal_2026_title_counts.csv"
US_2026_FILENAME = "us_2026_builtin.parquet"
US_2026_TITLES_FILENAME = "us_2026_title_counts.csv"
ELIGIBLE_JOBS_FILENAME = "eligible_cs_jobs.parquet"
SKILL_GROUPS_FILENAME = "skill_groups.csv"
ELIGIBLE_JOBS_US_FILENAME = "eligible_cs_jobs_us.parquet"
SKILL_GROUPS_US_FILENAME = "skill_groups_us.csv"
HARD_SKILL_RANKINGS_FILENAME = "hard_skill_rankings.csv"
SOFT_SKILL_RANKINGS_FILENAME = "soft_skill_rankings.csv"
HARD_SKILL_RANKINGS_US_FILENAME = "hard_skill_rankings_us.csv"
SOFT_SKILL_RANKINGS_US_FILENAME = "soft_skill_rankings_us.csv"
SUPPORTED_REGIONS = ("socal", "us")
DEFAULT_BUILD_REGION = "socal"

# Candidate profile used for the first eligibility pass.
CANDIDATE_MAX_BACHELOR_YEARS = 2
CANDIDATE_MAX_MASTER_YEARS = 0

# First geographic scope: San Diego through Los Angeles, plus nearby Southern California cities.
DEFAULT_REGION = "southern_california"
TARGET_YEAR = 2026

# Cities and labels that identify the first Southern California slice.
# Ambiguous names such as Pasadena or Glendale are accepted only with California context.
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
