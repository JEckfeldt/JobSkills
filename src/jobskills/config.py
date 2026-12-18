"""Project defaults for the first collection pass."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_RAW_DIR = PROJECT_ROOT / "data" / "raw"
DATA_INTERIM_DIR = PROJECT_ROOT / "data" / "interim"
DATA_PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATA_EXTERNAL_DIR = PROJECT_ROOT / "data" / "external"

# First geographic scope: San Diego through Los Angeles.
# Additional regions can be added after this slice is working.
DEFAULT_REGION = "southern_california"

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
    "irvine",
    "anaheim",
    "santa ana",
    "huntington beach",
    "costa mesa",
    "newport beach",
    "orange county",
    "fullerton",
    "garden grove",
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
    "southern california",
    "socal",
)
