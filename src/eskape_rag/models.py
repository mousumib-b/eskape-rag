from dataclasses import dataclass
from typing import List, Optional

@dataclass
class SequenceRecord:
    sequence_id: str
    header: str
    organism: str
    gene_name: str
    sequence: str
    source_file: str
    length: int

@dataclass
class KmerOccurrence:
    sequence_id: str
    gene_name: str
    source_file: str
    position: int
    sequence_length: int
    header: str

@dataclass
class SearchResult:
    query: str
    pathogen: str
    total_genes: int
    total_occurrences: int
    top_hits: List[dict]
    occurrences: List[KmerOccurrence]
    metadata: Optional[dict] = None
