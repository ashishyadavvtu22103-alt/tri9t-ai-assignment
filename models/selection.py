from sqlalchemy import Column, Integer, String

from database.database import Base


class Selection(Base):
    __tablename__ = "selections"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    version_id = Column(Integer, nullable=False)

    node_ids = Column(String, nullable=False)