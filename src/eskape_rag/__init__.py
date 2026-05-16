"""Eskape RAG: Acinetobacter baumannii 8-mer search package."""

from .config import DEFAULT_KMER_SIZE, DEFAULT_PATHOGEN
from .models import KmerOccurrence, SequenceRecord, SearchResult

__all__ = [
    "DEFAULT_KMER_SIZE",
    "DEFAULT_PATHOGEN",
    "KmerOccurrence",
    "SequenceRecord",
    "SearchResult",
]
