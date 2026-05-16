# RAG-Based K-mer Search Design for Pathogen Gene Occurrences

## Goal
Build a retrieval-augmented generation (RAG) pipeline that identifies specified nucleotide K-mers in all gene occurrences for a target pathogen using NCBI FASTA datasets.

## Objectives
- Ingest NCBI dataset FASTA files as the source corpus.
- Parse and index gene sequences for a target pathogen.
- Support user-specified nucleotide K-mer search queries.
- Return all matching gene occurrences with contextual metadata.
- Enable efficient retrieval and summarized output for downstream applications.
- Provide both summary text and JSON outputs.
- Include a full LLM-augmented retrieval layer for RAG-style results.

## Project Scope
- Target pathogen: `Acinetobacter baumannii`
- Fixed K-mer length: `8`
- No reverse complement matching
- Output formats: summary text and JSON
- Full LLM augmented retrieval layer for final result enrichment

## Design Overview
1. Data ingestion
2. Sequence parsing
3. Search index creation
4. Query handling
5. Retrieval and ranking
6. Output generation and validation

## 1. Data Ingestion
### Input data
- NCBI datasets exported as FASTA files.
- Each FASTA record includes a header and nucleotide sequence.
- Headers may contain accession, organism, gene/product, location, and other metadata.

### Ingestion steps
- Accept raw FASTA files from a local folder or NCBI dataset export.
- Validate file format and basic FASTA structure.
- Normalize line endings and remove non-sequence characters.

## 2. Sequence Parsing
### FASTA parser
- Read headers using `>` as record delimiter.
- Extract metadata fields from header text.
- Store sequence string as uppercase A/C/T/G/N only.

### Gene record model
- `accession` or sequence ID
- `organism` or pathogen name
- `gene` / `product` annotation
- `sequence` nucleotide string
- `length`
- `source_file`
- `header_text`

### Pathogen filtering
- Filter records to the requested pathogen name or taxonomic identifier.
- Support exact match and fuzzy matching for organism names.

## 3. Search Index Creation
### K-mer indexing strategy
- Precompute index entries for K-mers of size `K` from each sequence.
- Store occurrences at gene-level granularity.
- Record `start`, `end`, and flanking context where available.

### Candidate index options
- Inverted index: map each K-mer to list of gene occurrence objects.
- Sequence search: use direct substring search per query if index size is large.
- Hybrid: index frequent K-mers and fallback to scanning for rare queries.

### Index metadata
- `gene_id`
- `source_file`
- `pathogen`
- `gene_name`
- `occurrence_positions`
- `context_before`
- `context_after`

## 4. Query Handling
### Query inputs
- Target pathogen name / taxon ID.
- K-mer nucleotide string of fixed length `8`.
- Exact sequence matching only.
- Optional: report limit, minimum frequency, or gene filters.

### Query processing
- Normalize K-mer to uppercase and validate nucleotide alphabet.
- Match the 8-mer against indexed occurrences.
- For direct search fallback, use substring scanning of filtered sequences.

## 5. Retrieval and Ranking
### Retrieval criteria
- Exact 8-mer matches in gene sequences.
- Include all occurrences in each gene.
- Only forward-strand matches; reverse complement is excluded.

### Ranking heuristics
- Primary: gene occurrence count.
- Secondary: sequence coverage and match density.
- Tertiary: relevance of gene annotation or annotation quality.

## 6. Output and Summaries
### Output record structure
- `sequence_id`
- `gene_name`
- `organism`
- `pathogen`
- `source_file`
- `match_positions`
- `match_count`
- `sequence_length`
- `flanking_context`
- `header`

### Summary output
- Total gene records scanned
- Pathogen filter applied
- Total matching occurrences found
- Most frequent genes with K-mer hits

## Implementation Considerations
- `Python` for parsing, indexing, and search.
- Use `Biopython` or custom FASTA parser.
- Keep data loading and index building modular.
- Persist index to disk if datasets are large.
- Support streaming parse for large FASTA files.
- Add unit tests for FASTA parsing, pathogen matching, and K-mer search.
- Build an LLM augmented retrieval layer that:
  - converts matches into contextual passages
  - summarizes gene-level findings
  - generates user-facing text and structured JSON output
  - optionally enriches results with gene annotations and metadata

## Questions / Clarifications Needed
1. Which pathogen(s) should the first implementation support?
2. Do you want exact organism names, taxonomy IDs, or both?
3. What K-mer lengths are expected (fixed or variable)?
4. Should reverse complement matches be included automatically?
5. What output format is preferred (JSON, CSV, text summary, or RAG-ready payloads)?
6. Will the FASTA files include multi-gene genomes, plasmids, or mixed samples?
7. Do you need integrated retrieval augmentation with an LLM summary layer, or only the search backend?
