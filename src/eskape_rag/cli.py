import argparse
from pathlib import Path
from typing import Union

from .config import DEFAULT_KMER_SIZE, DEFAULT_PATHOGEN, DB_FILENAME
from .filter import filter_pathogen_records
from .indexer import build_kmer_index
from .ingestion import collect_fasta_files
from .llm import augment_with_llm
from .output import format_json, format_summary
from .parser import parse_fasta_file
from .retrieval import assemble_retrieval_passages
from .secrets import load_env_file
from .diagnostics import format_ingest_diagnostics, format_query_diagnostics
from .persistence import (
    count_kmer_occurrences,
    count_sequences,
    init_database,
    load_occurrences,
    save_sequences,
    save_occurrences,
)
from .config import DEFAULT_KMER_SIZE, DEFAULT_PATHOGEN, DB_FILENAME, ENV_FILE


def run_indexing(input_dir: str, db_path: Union[str, Path] = DB_FILENAME):
    fasta_files = collect_fasta_files(input_dir)
    connection = init_database(Path(db_path))

    records = []
    for path in fasta_files:
        for record in parse_fasta_file(path):
            records.append(record)

    filtered = list(filter_pathogen_records(records, DEFAULT_PATHOGEN))
    save_sequences(connection, filtered)

    index = build_kmer_index(filtered, DEFAULT_KMER_SIZE)
    total_occurrences = 0
    for kmer, occurrences in index.items():
        save_occurrences(connection, kmer, occurrences)
        total_occurrences += len(occurrences)

    stats = {
        "files": len(fasta_files),
        "records": len(records),
        "filtered": len(filtered),
        "kmer_keys": len(index),
        "occurrences": total_occurrences,
    }
    return index, stats


def run_query(kmer: str, db_path: Union[str, Path] = DB_FILENAME):
    connection = init_database(Path(db_path))
    occurrences = load_occurrences(connection, kmer.upper())
    query_stats = {
        "sequence_count": count_sequences(connection),
        "kmer_occurrence_count": count_kmer_occurrences(connection, kmer.upper()),
    }
    result = assemble_retrieval_passages(occurrences, kmer.upper(), DEFAULT_PATHOGEN)
    return result, query_stats


def main():
    loaded = load_env_file(ENV_FILE)
    if loaded:
        print(f"Loaded {loaded} environment variables from {ENV_FILE}")

    parser = argparse.ArgumentParser(
        description="Acinetobacter baumannii 8-mer RAG search prototype"
    )
    parser.add_argument("--ingest", help="Input FASTA directory or file path")
    parser.add_argument("--query", help="Exact 8-mer nucleotide sequence to search")
    parser.add_argument("--db", default=str(DB_FILENAME), help="SQLite database path")
    parser.add_argument(
        "--no-llm",
        action="store_true",
        help="Skip LLM augmentation when printing results",
    )
    args = parser.parse_args()

    if args.ingest:
        _, stats = run_indexing(args.ingest, args.db)
        print(f"Indexed FASTA files from {args.ingest} into {args.db}")
        print(format_ingest_diagnostics(stats))

    if args.query:
        result, query_stats = run_query(args.query, args.db)
        print(format_summary(result))
        print("\nJSON output:\n")
        print(format_json(result))
        print("\n" + format_query_diagnostics(query_stats))
        if not args.no_llm:
            print("\nLLM augmented summary:\n")
            print(augment_with_llm(result))


if __name__ == "__main__":
    main()
