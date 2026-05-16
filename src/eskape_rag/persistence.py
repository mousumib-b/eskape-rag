import sqlite3
from pathlib import Path
from typing import Iterable

from .models import KmerOccurrence, SequenceRecord


def init_database(path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS sequences (" 
        "sequence_id TEXT PRIMARY KEY, "
        "header TEXT, "
        "organism TEXT, "
        "gene_name TEXT, "
        "sequence TEXT, "
        "source_file TEXT, "
        "length INTEGER"
        ")"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS kmer_occurrences (" 
        "kmer TEXT, "
        "sequence_id TEXT, "
        "gene_name TEXT, "
        "source_file TEXT, "
        "position INTEGER, "
        "sequence_length INTEGER, "
        "header TEXT"
        ")"
    )
    conn.execute("CREATE INDEX IF NOT EXISTS idx_kmer ON kmer_occurrences(kmer)")
    conn.commit()
    return conn


def save_sequences(conn: sqlite3.Connection, records: Iterable[SequenceRecord]) -> None:
    values = [
        (
            record.sequence_id,
            record.header,
            record.organism,
            record.gene_name,
            record.sequence,
            record.source_file,
            record.length,
        )
        for record in records
    ]
    conn.executemany(
        "INSERT OR REPLACE INTO sequences " 
        "(sequence_id, header, organism, gene_name, sequence, source_file, length) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)",
        values,
    )
    conn.commit()


def save_occurrences(conn: sqlite3.Connection, kmer: str, occurrences: Iterable[KmerOccurrence]) -> None:
    values = [
        (
            kmer,
            occurrence.sequence_id,
            occurrence.gene_name,
            occurrence.source_file,
            occurrence.position,
            occurrence.sequence_length,
            occurrence.header,
        )
        for occurrence in occurrences
    ]
    conn.executemany(
        "INSERT INTO kmer_occurrences "
        "(kmer, sequence_id, gene_name, source_file, position, sequence_length, header) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)",
        values,
    )
    conn.commit()


def load_occurrences(conn: sqlite3.Connection, kmer: str) -> list[KmerOccurrence]:
    cursor = conn.execute(
        "SELECT sequence_id, gene_name, source_file, position, sequence_length, header "
        "FROM kmer_occurrences WHERE kmer = ?",
        (kmer,),
    )
    return [
        KmerOccurrence(*row)
        for row in cursor.fetchall()
    ]


def count_sequences(conn: sqlite3.Connection) -> int:
    cursor = conn.execute("SELECT COUNT(*) FROM sequences")
    return cursor.fetchone()[0]


def count_kmer_occurrences(conn: sqlite3.Connection, kmer: str) -> int:
    cursor = conn.execute(
        "SELECT COUNT(*) FROM kmer_occurrences WHERE kmer = ?",
        (kmer,),
    )
    return cursor.fetchone()[0]
