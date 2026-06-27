from app.database.database import engine
from app.models.user import User
from app.database.database import Base
from app.models.document_history import DocumentHistory

Base.metadata.create_all(
    bind=engine
)

print("Database Created")