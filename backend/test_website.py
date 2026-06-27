from app.services.website_service import extract_website_text

text = extract_website_text(
    "https://en.wikipedia.org/wiki/Artificial_intelligence"
)

print(text[:2000])