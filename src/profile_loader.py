"""
Profile Loader - Extract text from documents and create profile context.
"""

import os
from pathlib import Path
from pypdf import PdfReader
from docx import Document
from .config import Config


class ProfileLoader:
    """Loads and processes profile documents."""

    def __init__(self):
        """Initialize the profile loader."""
        self.files_dir = Path(Config.FILES_DATABASE_DIR)
        self.profile_text = ""

    def load_pdf(self, file_path: Path) -> str:
        """
        Extract text from a PDF file.

        Args:
            file_path: Path to the PDF file

        Returns:
            Extracted text as string
        """
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text.strip()
        except Exception as e:
            print(f"Error reading PDF {file_path}: {e}")
            return ""

    def load_docx(self, file_path: Path) -> str:
        """
        Extract text from a DOCX file.

        Args:
            file_path: Path to the DOCX file

        Returns:
            Extracted text as string
        """
        try:
            doc = Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text.strip()
        except Exception as e:
            print(f"Error reading DOCX {file_path}: {e}")
            return ""

    def load_all_documents(self) -> str:
        """
        Load all documents from the files_database directory.

        Returns:
            Combined text from all documents
        """
        if not self.files_dir.exists():
            print(f"Warning: {self.files_dir} does not exist")
            return "No profile documents found."

        profile_parts = []

        # Process all files in the directory
        for file_path in self.files_dir.iterdir():
            if file_path.is_file():
                file_name = file_path.name
                print(f"Loading: {file_name}")

                if file_path.suffix.lower() == ".pdf":
                    content = self.load_pdf(file_path)
                    if content:
                        profile_parts.append(f"# {file_name}\n{content}\n")

                elif file_path.suffix.lower() == ".docx":
                    content = self.load_docx(file_path)
                    if content:
                        profile_parts.append(f"# {file_name}\n{content}\n")

                elif file_path.suffix.lower() == ".txt":
                    try:
                        content = file_path.read_text(encoding="utf-8")
                        if content:
                            profile_parts.append(f"# {file_name}\n{content}\n")
                    except Exception as e:
                        print(f"Error reading TXT {file_path}: {e}")

        if not profile_parts:
            return "No valid documents found in profile."

        # Combine all documents
        self.profile_text = "\n---\n\n".join(profile_parts)
        return self.profile_text

    def get_profile(self) -> str:
        """
        Get the loaded profile text.

        Returns:
            Profile text string
        """
        if not self.profile_text:
            self.load_all_documents()
        return self.profile_text


# Convenience function for easy usage
def load_profile() -> str:
    """
    Load profile documents and return as a single string.

    Returns:
        Combined profile text
    """
    loader = ProfileLoader()
    return loader.load_all_documents()
