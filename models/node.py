from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from database.database import Base


class Node(Base):
    __tablename__ = "nodes"

    id = Column(Integer, primary_key=True, index=True)

    heading = Column(String, nullable=False)

    level = Column(Integer, nullable=False)

    body = Column(Text)

    content_hash = Column(String)

    parent_id = Column(Integer, ForeignKey("nodes.id"), nullable=True)

    version_id = Column(Integer, ForeignKey("versions.id"))

    parent = relationship("Node", remote_side=[id])

    version = relationship("Version")