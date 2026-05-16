from .models import SearchResult
from .llm_client import generate_llm_summary


def summarize_results(result: SearchResult) -> str:
    lines = [
        f"Pathogen: {result.pathogen}",
        f"Query K-mer: {result.query}",
        f"Total genes with matches: {result.total_genes}",
        f"Total occurrences: {result.total_occurrences}",
    ]

    if result.top_hits:
        lines.append("Top matching genes:")
        for entry in result.top_hits[:5]:
            lines.append(f"  - {entry['sequence_id']}: {entry['occurrence_count']} hits")

    lines.append("\nThis summary is ready for LLM augmentation.")
    return "\n".join(lines)


def build_prompt(result: SearchResult) -> str:
    return (
        "Extract the most important findings from the following Acinetobacter baumannii 8-mer search results:\n"
        f"Query: {result.query}\n"
        f"Total genes: {result.total_genes}\n"
        f"Total occurrences: {result.total_occurrences}\n"
        "Provide a concise summary and highlight the highest-confidence gene matches.\n"
    )


def augment_with_llm(result: SearchResult) -> str:
    prompt = build_prompt(result)
    return generate_llm_summary(prompt)
