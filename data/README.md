# Data Folder

This folder is intended for FASTA files used by the Acinetobacter baumannii 8-mer RAG search prototype.

## Suggested FASTA file
- `A_baumannii_reference.fasta`

## Example source
Download a genome or gene FASTA file for Acinetobacter baumannii from NCBI Datasets or NCBI Genome.

A good candidate is a reference assembly such as:
- `GCF_000015425.1_ASM1542v1_genomic.fna`
- or a plasmid/genome FASTA export for `Acinetobacter baumannii`

## Usage
Place one or more FASTA files in this directory and run:

```powershell
python -m eskape_rag.cli --ingest data --query ACGTACGT
```

## Download helper
To download the suggested Acinetobacter baumannii reference FASTA directly from NCBI, run:

```powershell
python -m eskape_rag.download --output-dir data --filename A_baumannii_reference.fasta
```

This will download the NCBI assembly `GCF_000015425.1_ASM1542v1` and extract it into `data/A_baumannii_reference.fasta`.

## Using API keys from a secrets file
Create a `.env` file in the project root and add your key values there:

```text
OPENAI_API_KEY=your_openai_api_key_here
HUGGINGFACE_API_KEY=your_huggingface_api_key_here
HUGGINGFACE_MODEL=google/flan-t5-small
```

The CLI will automatically load `.env` at startup and use the values if available.

## Free LLM option
The package now supports a local Hugging Face model fallback if you do not have an OpenAI account. Install the extra dependencies and set `HUGGINGFACE_MODEL` to use a local model such as `google/flan-t5-small`.
