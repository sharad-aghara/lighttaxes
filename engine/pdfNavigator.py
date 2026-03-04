import fitz
from config.settings import IRS_INSTRUCTIONS_PATH

class PDFNavigator:

    def __init__(self):
        self.doc = fitz.open(IRS_INSTRUCTIONS_PATH)

    def extract_tax_table_section(self):

        collecting = False
        text = ""

        for page in self.doc:

            page_text = page.get_text()

            if "2024 Tax Table" in page_text:
                collecting = True

            if collecting:
                text += page_text

            # Stop after table ends
            if collecting and "Tax Computation Worksheet" in page_text:
                break

        return text
    
    def get_full_text(self):
        text = ""
        for page in self.doc:
            text += page.get_text()
        return text
