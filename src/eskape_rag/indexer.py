from collections import defaultdict
from typing import Dict, Iterable, List

from .config import DEFAULT_KMER_SIZE
from .models import KmerOccurrence, SequenceRecord


def build_kmer_index(
    records: Iterable[SequenceRecord],
    kmer_size: int = DEFAULT_KMER_SIZE,
) -> Dict[str, List[KmerOccurrence]]:
    index: Dict[str, List[KmerOccurrence]] = defaultdict(list)

    for record in records:
        sequence = record.sequence
        max_start = len(sequence) - kmer_size + 1
        if max_start < 1:
            continue

        for start in range(max_start):
            kmer = sequence[start : start + kmer_size]
            if len(kmer) != kmer_size:
                continue

            index[kmer].append(
                KmerOccurrence(
                    sequence_id=record.sequence_id,
                    gene_name=record.gene_name,
                    source_file=record.source_file,
                    position=start + 1,
                    sequence_length=record.length,
                    header=record.header,
                )
            )

    return dict(index)
