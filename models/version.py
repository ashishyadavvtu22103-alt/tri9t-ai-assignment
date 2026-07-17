from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship

from database.database import Base


class Version(Base):
    __tablename__ = "versions"

    id = Column(Integer, primary_key=True, index=True)

    version_number = Column(Integer, nullable=False)

    document_id = Column(Integer, ForeignKey("documents.id"))

    document = relationship("Document")