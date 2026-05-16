from pathlib import Path
from typing import Iterator

from Bio import SeqIO

from .models import SequenceRecord


def parse_fasta_file(path: Path) -> Iterator[SequenceRecord]:
    for record in SeqIO.parse(path, "fasta"):
        sequence = str(record.seq).upper().replace("\n", "").replace(" ", "")
        if not sequence:
            continue

        header = record.description or record.id
        gene_name = record.name
        organism = "Unknown"

        # Use the record description as a fallback for metadata extraction.
        if "organism=" in header.lower() or "os=" in header.lower():
            organism = header

        yield SequenceRecord(
            sequence_id=str(record.id),
            header=header,
            organism=organism,
            gene_name=gene_name,
            sequence=sequence,
            source_file=str(path),
            length=len(sequence),
        )
