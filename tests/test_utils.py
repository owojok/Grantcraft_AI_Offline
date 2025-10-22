# tests/test_utils.py
import unittest
from unittest.mock import patch, MagicMock
from src.utils.text_sanitizer import sanitize_text
from src.utils.text_extraction import extract_text_from_pdf, extract_text_from_docx, extract_text

class TestTextSanitizer(unittest.TestCase):
    def test_sanitize_text(self):
        self.assertEqual(sanitize_text("  test\ntext  "), "test text")
        self.assertEqual(sanitize_text("\u200btest"), "test")
        self.assertEqual(sanitize_text("N 1,000"), "₦1,000")

class TestTextExtraction(unittest.TestCase):
    @patch("os.path.exists", return_value=True)
    @patch("pdfplumber.open")
    def test_extract_text_from_pdf(self, mock_pdfplumber_open, mock_os_path_exists):
        mock_pdf = MagicMock()
        mock_pdf.pages = [MagicMock(extract_text=lambda: "pdf text")]
        mock_pdfplumber_open.return_value.__enter__.return_value = mock_pdf
        self.assertEqual(extract_text_from_pdf("dummy.pdf"), "pdf text")

    @patch("src.utils.text_extraction.Document")
    def test_extract_text_from_docx(self, mock_docx_document):
        mock_doc = MagicMock()
        mock_doc.paragraphs = [MagicMock(text="docx text")]
        mock_doc.sections = []
        mock_doc.tables = []
        mock_docx_document.return_value = mock_doc
        self.assertEqual(extract_text_from_docx("dummy.docx"), "docx text")

    @patch("src.utils.text_extraction.extract_text_from_pdf")
    @patch("src.utils.text_extraction.extract_text_from_docx")
    def test_extract_text(self, mock_extract_docx, mock_extract_pdf):
        extract_text("dummy.pdf")
        mock_extract_pdf.assert_called_once_with("dummy.pdf")
        extract_text("dummy.docx")
        mock_extract_docx.assert_called_once_with("dummy.docx")
        with self.assertRaises(ValueError):
            extract_text("dummy.txt")

if __name__ == "__main__":
    unittest.main()
