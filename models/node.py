from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from database.database import Base


class Node(Base):
    __tablename__ = "nodes"

    id = Column(Integer, primary_key=True, index=True)

    heading = Column(String, nullable=False)

    level = Column(Integer, nullable=False)

    body = Column(Text, nullable=True)

    content_hash = Column(String, nullable=False)

    parent_id = Column(Integer, ForeignKey("nodes.id"), nullable=True)

    version_id = Column(Integer, ForeignKey("versions.id"))

    # Parent -> Child relationship
    parent = relationship(
        "Node",
        remote_side=[id],
        back_populates="children"
    )

    children = relationship(
        "Node",
        back_populates="parent",
        cascade="all, delete-orphan"
    )

    # Version relationship
    version = relationship(
        "Version",
        back_populates="nodes"
    )