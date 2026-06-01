from pathlib import Path

# ======================================
# BASE PATHS
# ======================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
FINAL_DIR = DATA_DIR / "final"

HTML_DIR = RAW_DIR / "html"

REPORTS_DIR = BASE_DIR / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

# ======================================
# SETTINGS
# ======================================

LAST_N_MATCHES = 10

# ======================================
# TEAMS
# ======================================

TEAMS = {
    "Colombia": [
        HTML_DIR / "colombia.html",
        HTML_DIR / "colombia_2025.html",
    ],

    "Portugal": [
        HTML_DIR / "portugal.html",
        HTML_DIR / "portugal_2025.html",
    ],

    "Uzbekistan": [
        HTML_DIR / "uzbekistan.html",
        HTML_DIR / "uzbekistan_2025.html",
    ],

    "DR Congo": [
        HTML_DIR / "dr_congo.html",
        HTML_DIR / "dr_congo_2025.html",
    ],
}

# ======================================
# OUTPUT FILES
# ======================================

RAW_MATCHES_FILE = RAW_DIR / "group_k_last_10_raw.csv"

CLEAN_MATCHES_FILE = (
    PROCESSED_DIR / "group_k_last_10_clean.csv"
)

SUMMARY_FILE = FINAL_DIR / "group_k_summary.csv"

TABLEAU_FILE = FINAL_DIR / "group_k_tableau.csv"