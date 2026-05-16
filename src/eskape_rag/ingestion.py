from pathlib import Path
from typing import Iterator

from .models import SequenceRecord

FASTA_EXTENSIONS = {".fasta", ".fa", ".fna", ".ffn"}


def discover_fasta_files(input_path: Path) -> Iterator[Path]:
    if input_path.is_file():
        yield input_path
        return

    for path in sorted(input_path.rglob("*")):
        if path.suffix.lower() in FASTA_EXTENSIONS:
            yield path


def collect_fasta_files(input_path: str) -> list[Path]:
    path = Path(input_path)
    return list(discover_fasta_files(path))
