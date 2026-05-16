from typing import List

from .models import KmerOccurrence, SearchResult


def assemble_retrieval_passages(
    occurrences: List[KmerOccurrence],
    query: str,
    pathogen: str,
) -> SearchResult:
    total_occurrences = len(occurrences)
    genes = {}

    for item in occurrences:
        key = item.sequence_id
        genes.setdefault(key, 0)
        genes[key] += 1

    top_hits = [
        {"sequence_id": sequence_id, "occurrence_count": count}
        for sequence_id, count in sorted(genes.items(), key=lambda pair: pair[1], reverse=True)
    ]

    return SearchResult(
        query=query,
        pathogen=pathogen,
        total_genes=len(genes),
        total_occurrences=total_occurrences,
        top_hits=top_hits,
        occurrences=occurrences,
    )
