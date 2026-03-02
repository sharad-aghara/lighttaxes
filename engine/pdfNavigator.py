import fitz  # PyMuPDF
from config.settings import IRS_INSTRUCTIONS_PATH


class PDFNavigator:

    def __init__(self):
        self.doc = fitz.open(IRS_INSTRUCTIONS_PATH)

    def extract_tax_table_section(self):
        for page in self.doc:
            text = page.get_text()
            if "Tax Table" in text:
                return text
            
        return ""
