from typing import Dict, List

from .models import KmerOccurrence


def search_kmer(index: Dict[str, List[KmerOccurrence]], kmer: str) -> List[KmerOccurrence]:
    return index.get(kmer.upper(), [])
