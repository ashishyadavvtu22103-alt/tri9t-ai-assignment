from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from database.database import Base


class Version(Base):
    __tablename__ = "versions"

    id = Column(Integer, primary_key=True, index=True)

    version_name = Column(String, nullable=False)

    document_id = Column(Integer, ForeignKey("documents.id"))

    document = relationship(
        "Document",
        back_populates="versions"
    )

    nodes = relationship(
        "Node",
        back_populates="version",
        cascade="all, delete-orphan"
    )