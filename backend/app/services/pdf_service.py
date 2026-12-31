from pathlib import Path

from pypdf import PdfReader


def extract_pdf_text(file_path: str) -> str:
    """
    Extract text from all pages of a PDF file.

    Args:
        file_path: Path to the PDF file.

    Returns:
        Combined text from all pages.
    """

    reader = PdfReader(file_path)
    page_texts = []

    for page in reader.pages:
        page_texts.append(page.extract_text().rstrip("\n"))

    return "\n".join(page_texts)


if __name__ == "__main__":
    backend_dir = Path(__file__).resolve().parents[2]
    pdf_path = backend_dir / "tests" / "fixtures" / "sample-student-cv.pdf"
    print(extract_pdf_text(str(pdf_path)))