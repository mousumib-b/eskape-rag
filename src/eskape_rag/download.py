import argparse
import gzip
import os
import shutil
import tempfile
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

NCBI_AB_REFERENCE_URL = (
    "https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/015/425/"
    "GCF_000015425.1_ASM1542v1/GCF_000015425.1_ASM1542v1_genomic.fna.gz"
)


def download_file(url: str, dest_path: Path) -> None:
    request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urlopen(request) as response, open(dest_path, "wb") as out_file:
            shutil.copyfileobj(response, out_file)
    except (HTTPError, URLError) as exc:
        raise RuntimeError(f"Unable to download {url}: {exc}")


def download_ab_reference(output_dir: str = "data", filename: str = "A_baumannii_reference.fasta") -> Path:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    target_path = output_path / filename

    with tempfile.NamedTemporaryFile(suffix=".gz", delete=False) as tmp_file:
        temp_path = Path(tmp_file.name)

    try:
        download_file(NCBI_AB_REFERENCE_URL, temp_path)
        with gzip.open(temp_path, "rb") as gz_file, open(target_path, "wb") as dest_file:
            shutil.copyfileobj(gz_file, dest_file)
    finally:
        if temp_path.exists():
            temp_path.unlink()

    return target_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download Acinetobacter baumannii reference FASTA from NCBI.")
    parser.add_argument("--output-dir", default="data", help="Destination directory for the FASTA file")
    parser.add_argument("--filename", default="A_baumannii_reference.fasta", help="Output FASTA filename")
    args = parser.parse_args()

    result_path = download_ab_reference(args.output_dir, args.filename)
    print(f"Downloaded and extracted reference FASTA to: {result_path}")
