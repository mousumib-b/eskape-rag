import json
from typing import Any

from .models import SearchResult


def format_summary(result: SearchResult) -> str:
    lines = [
        f"Acinetobacter baumannii 8-mer search for {result.query}",
        f"Total genes matched: {result.total_genes}",
        f"Total occurrences found: {result.total_occurrences}",
    ]
    if result.top_hits:
        lines.append("Top gene hits:")
        for hit in result.top_hits[:5]:
            lines.append(f" - {hit['sequence_id']}: {hit['occurrence_count']} occurrences")

    return "\n".join(lines)


def format_json(result: SearchResult) -> str:
    payload = {
        "query": result.query,
        "pathogen": result.pathogen,
        "total_genes": result.total_genes,
        "total_occurrences": result.total_occurrences,
        "top_hits": result.top_hits,
        "occurrences": [
            {
                "sequence_id": item.sequence_id,
                "gene_name": item.gene_name,
                "source_file": item.source_file,
                "position": item.position,
                "sequence_length": item.sequence_length,
                "header": item.header,
            }
            for item in result.occurrences
        ],
    }
    return json.dumps(payload, indent=2)
