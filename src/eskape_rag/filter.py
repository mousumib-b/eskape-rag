from typing import Iterable, Iterator

from .config import DEFAULT_PATHOGEN
from .models import SequenceRecord


def normalize_organism(text: str) -> str:
    return text.lower().strip()


def filter_pathogen_records(
    records: Iterable[SequenceRecord],
    pathogen: str = DEFAULT_PATHOGEN,
) -> Iterator[SequenceRecord]:
    target = normalize_organism(pathogen)
    for record in records:
        if target in normalize_organism(record.organism):
            yield record
