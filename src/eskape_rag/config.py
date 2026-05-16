from pathlib import Path

DEFAULT_PATHOGEN = "Acinetobacter baumannii"
DEFAULT_KMER_SIZE = 8
VALID_NUCLEOTIDES = {"A", "C", "G", "T", "N"}

DATA_DIR = Path("data")
DB_FILENAME = Path("eskape_rag.db")
ENV_FILE = Path(".env")
