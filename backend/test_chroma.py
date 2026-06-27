from app.services.vector_service import collection

results = collection.get(
    where={
        "source_type": "pdf"
    }
)

print("PDF IDS COUNT:", len(results["ids"]))
print(results)