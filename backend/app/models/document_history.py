from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey
from sqlalchemy import Text

from app.database.database import Base


class DocumentHistory(Base):

    __tablename__ = "document_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    source_type = Column(
        String
    )

    source_name = Column(
        String
    )

    content = Column(
        Text
    )   