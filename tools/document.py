from markitdown import MarkItDown, StreamInfo
from io import BytesIO
from pathlib import Path
from pydantic import Field

SUPPORTED_EXTENSIONS = {".pdf", ".docx"}


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    file_path: Path = Field(
        description="Absolute or relative path to a PDF or DOCX file to convert"
    ),
) -> str:
    """Convert a PDF or DOCX file on disk to markdown-formatted text.

    Reads the file at the given path, detects its type from the file extension,
    and returns the full document content as a markdown string.

    When to use:
    - When you have a local file path to a PDF or DOCX document and need its text content
    - When you want to extract structured text from a Word document or PDF for analysis

    When NOT to use:
    - For scanned PDFs without embedded text (OCR is not performed)
    - For file formats other than .pdf and .docx

    Examples:
    >>> document_path_to_markdown(Path("report.pdf"))
    "# Report Title\\n\\nSection content..."
    >>> document_path_to_markdown(Path("/docs/spec.docx"))
    "# Specification\\n\\n..."
    """
    path = Path(file_path)

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type '{path.suffix}'. Must be one of: {', '.join(SUPPORTED_EXTENSIONS)}"
        )

    if not path.exists():
        raise FileNotFoundError(f"No file found at: {path}")

    return binary_document_to_markdown(path.read_bytes(), path.suffix.lstrip("."))
