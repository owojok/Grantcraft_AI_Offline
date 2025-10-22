# create_dummy_docx.py
from docx import Document

document = Document()
document.add_paragraph("This is a test proposal. Our objective is to test the system. The budget is N 1,000,000. The project will last for 6 months. A report will be generated.")
document.save("test_proposal.docx")
