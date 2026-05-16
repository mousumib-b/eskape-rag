# Module Layout for Acinetobacter baumannii 8-mer RAG Search

## Package structure

- `src/eskape_rag/`
  - `__init__.py`
  - `config.py`
  - `models.py`
  - `ingestion.py`
  - `parser.py`
  - `filter.py`
  - `indexer.py`
  - `persistence.py`
  - `query.py`
  - `retrieval.py`
  - `llm.py`
  - `output.py`
  - `cli.py`

## Module responsibilities

- `config.py`
  - shared constants for pathogen, K-mer size, valid nucleotides, and default paths

- `models.py`
  - data classes for structured sequence records, K-mer occurrences, and search results

- `ingestion.py`
  - discover FASTA files in input folders and handle file path resolution

- `parser.py`
  - parse FASTA records with Biopython and normalize sequence data

- `filter.py`
  - retain only `Acinetobacter baumannii` records before indexing

- `indexer.py`
  - build an exact 8-mer inverted index from filtered sequences

- `persistence.py`
  - persist sequences and K-mer occurrences to SQLite
  - support database initialization and query loading

- `query.py`
  - execute exact 8-mer lookups against the in-memory index or SQLite persistence

- `retrieval.py`
  - assemble search results and ranking payloads for RAG

- `llm_client.py`
  - provide optional OpenAI LLM connectivity and API integration

- `download.py`
  - download and extract NCBI Acinetobacter baumannii FASTA references into `data/`

- `llm.py`
  - build prompt templates, summary text, and call the LLM client for augmentation

- `output.py`
  - render human-readable summary text and structured JSON output

- `cli.py`
  - orchestrate ingestion, indexing, query execution, and response formatting

- `demo.py`
  - sample end-to-end ingestion/query demo script for the prototype

## Development workflow

1. Ingest FASTA files with `cli.py --ingest PATH`
2. Build the 8-mer index and persist data in SQLite
3. Query with `cli.py --query KMER`
4. Consume both summary text and JSON output
5. Extend the LLM layer with a real model integration
