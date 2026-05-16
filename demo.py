import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from eskape_rag.cli import run_indexing, run_query
from eskape_rag.output import format_json, format_summary
from eskape_rag.llm import augment_with_llm


def demo_ingest_and_query(fasta_input: str, query_kmer: str, db_path: str = "eskape_rag.db"):
    print(f"Ingesting FASTA from: {fasta_input}")
    run_indexing(fasta_input, db_path)
    print(f"Running query for {query_kmer}")
    result = run_query(query_kmer, db_path)
    print("\nSummary:\n")
    print(format_summary(result))
    print("\nJSON:\n")
    print(format_json(result))
    print("\nLLM Augmented Summary:\n")
    print(augment_with_llm(result))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python demo.py <fasta_path> <8-mer>")
        sys.exit(1)

    demo_ingest_and_query(sys.argv[1], sys.argv[2])
