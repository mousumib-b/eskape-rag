from typing import Dict


def format_ingest_diagnostics(stats: Dict[str, int]) -> str:
    lines = [
        "Diagnostics:",
        f"  FASTA files discovered: {stats.get('files', 0)}",
        f"  total sequence records parsed: {stats.get('records', 0)}",
        f"  pathogen records kept: {stats.get('filtered', 0)}",
        f"  unique indexed 8-mers: {stats.get('kmer_keys', 0)}",
        f"  total k-mer occurrences indexed: {stats.get('occurrences', 0)}",
    ]
    return "\n".join(lines)


def format_query_diagnostics(stats: Dict[str, int]) -> str:
    lines = [
        "Query diagnostics:",
        f"  database sequences loaded: {stats.get('sequence_count', 0)}",
        f"  indexed k-mer occurrences for query: {stats.get('kmer_occurrence_count', 0)}",
    ]
    return "\n".join(lines)
