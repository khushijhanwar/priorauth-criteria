from pathlib import Path
from pypdf import PdfReader


def read_policy(path: str) -> list[str]:
    """Return the policy text as a list of pages."""
    p = Path(path)
    if p.suffix.lower() == ".pdf":
        return [page.extract_text() or "" for page in PdfReader(p).pages]
    return [p.read_text()]
