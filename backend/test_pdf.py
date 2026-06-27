from app.services.pdf_service import extract_pdf_text

text = extract_pdf_text(
    "sample_files/Avanthika Suresh Resume(2026).pdf"
)

print(text[:2000])