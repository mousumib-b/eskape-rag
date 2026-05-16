# Architecture and Component Model for Acinetobacter baumannii 8-mer RAG Search

## Overview
This architecture is built for:
- Python
- `Biopython` for FASTA ingestion
- custom 8-mer inverted index
- `SQLite` for persistence and metadata
- full RAG layer for LLM-augmented summary and JSON output

The system is designed to ingest FASTA files, build a pathogen-specific index, perform exact 8-mer search, and generate both structured JSON and narrative summaries.

## High-Level Components
1. Data Ingestion
2. Sequence Parsing
3. Pathogen Filtering
4. 8-mer Index Builder
5. Persistence Store
6. Query Engine
7. Retrieval Layer
8. LLM Augmentation Layer
9. Output Formatter
10. API / Orchestration Interface

## Component Details

### 1. Data Ingestion
Purpose:
- Load FASTA files from local storage or dataset exports.
- Validate file structure and clean sequences.

Responsibilities:
- Discover files in the input directory.
- Read file streams safely for large FASTA data.
- Normalize line endings and remove whitespace.

Interfaces:
- Input: filesystem path(s), file handles
- Output: raw FASTA record stream

### 2. Sequence Parsing
Purpose:
- Convert FASTA text into structured records.
- Extract header metadata and nucleotide sequences.

Responsibilities:
- Use `Biopython.SeqIO.parse` for FASTA scanning.
- Normalize sequence to uppercase A/C/T/G/N.
- Map FASTA headers to internal metadata fields.

Key outputs:
- `SequenceRecord`
  - `sequence_id`
  - `header`
  - `organism`
  - `gene_name`
  - `sequence`
  - `source_file`
  - `length`

### 3. Pathogen Filtering
Purpose:
- Retain only records belonging to `Acinetobacter baumannii`.

Responsibilities:
- Match organism name or taxonomy annotation.
- Support exact matching and normalized comparisons.
- Reject non-pathogen records before indexing.

### 4. 8-mer Index Builder
Purpose:
- Build a custom inverted index for exact 8-mer occurrences.

Responsibilities:
- Slide an 8-length window across each filtered sequence.
- Record one entry per occurrence with gene context.
- Store positions and optional flanking context.

Index structure:
- `Dict[str, List[Occurrence]]`
- `Occurrence`
  - `sequence_id`
  - `gene_name`
  - `source_file`
  - `position`
  - `match_count`
  - `sequence_length`
  - `header`

### 5. Persistence Store
Purpose:
- Persist index, sequence metadata, and query results.

Responsibilities:
- Save parsed records and index entries to SQLite.
- Provide fast metadata lookup by `sequence_id` or gene.
- Store optional index statistics and dataset provenance.

Schema suggestions:
- `sequences` table
- `genes` table
- `kmer_occurrences` table
- `search_history` / `query_log`

### 6. Query Engine
Purpose:
- Execute exact 8-mer search over stored data.

Responsibilities:
- Normalize and validate query K-mer strings.
- Lookup occurrences in the inverted index.
- Aggregate and rank gene-level results.
- Fetch metadata from SQLite for each hit.

Search rules:
- Exact 8-mer match only
- No reverse complement matching
- Pathogen-specific results only

### 7. Retrieval Layer
Purpose:
- Assemble relevant gene occurrences into retrieval passages.

Responsibilities:
- Collect matching records and positions.
- Build context passages around each hit.
- Deduplicate records by gene or sequence.
- Prepare payloads for the LLM layer.

### 8. LLM Augmentation Layer
Purpose:
- Generate narrative summaries and highlight relevance.

Responsibilities:
- Convert retrieved passages into prompt-ready context.
- Create summary text that explains findings.
- Generate structured JSON output alongside the summary.

Possible tasks:
- Summarize top matching genes.
- Explain the pathogen filter and search scope.
- Note total occurrences and sequence coverage.

### 9. Output Formatter
Purpose:
- Provide user-facing summary text and JSON payloads.

Responsibilities:
- Render summary text for human consumption.
- Serialize search results into JSON.
- Include:
  - pathogen name
  - query K-mer
  - total matching genes
  - total occurrences
  - top genes and positions
  - source file metadata

### 10. API / Orchestration Interface
Purpose:
- Coordinate component workflows.
- Provide a CLI or service interface.

Responsibilities:
- Accept search requests.
- Trigger ingestion, indexing, or query execution.
- Return formatted responses.

Possible interfaces:
- CLI script
- lightweight REST API
- notebook / batch job orchestration

## Data Flow
1. Input FASTA file → Data Ingestion
2. Raw records → Sequence Parsing
3. Filtered by pathogen → Pathogen Filtering
4. Sequences → 8-mer Index Builder
5. Index and metadata → Persistence Store
6. User K-mer query → Query Engine
7. Matches → Retrieval Layer
8. Retrieved evidence → LLM Augmentation Layer
9. Final summary + JSON → Output Formatter

## Technology Justification
- Python: high productivity, rich bioinformatics ecosystem
- Biopython: reliable FASTA parsing and sequence handling
- Custom inverted index: ideal for exact 8-mer lookup and small memory footprint
- SQLite: stable, embedded persistence with metadata querying
- LLM augmentation: enables RAG output, summarization, and context-aware explanation

## Component Model Diagram
```mermaid
flowchart TB
  A[FASTA Files] --> B[Data Ingestion]
  B --> C[Sequence Parsing]
  C --> D[Pathogen Filtering]
  D --> E[8-mer Index Builder]
  E --> F[SQLite Persistence]
  G[User Query] --> H[Query Engine]
  H --> I[Retrieval Layer]
  I --> J[LLM Augmentation]
  J --> K[Output Formatter]
  F --> H
  F --> I
  K --> L[Summary Text]
  K --> M[JSON Response]
```

## Risks and Mitigations
- Large FASTA files may exceed memory if loaded fully.
  - Mitigation: stream records and build indexes incrementally.
- Metadata extraction from headers can be inconsistent.
  - Mitigation: normalize headers and fallback to raw header text.
- SQLite may be slower for huge occurrence tables.
  - Mitigation: index key columns and use batch inserts.

## Next Step
- Define module boundaries and file layout.
- Create a prototype for FASTA ingestion, indexing, and query execution.
- Design the LLM prompt template for retrieval augmentation.
