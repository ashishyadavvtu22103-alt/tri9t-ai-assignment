import hashlib

from database.database import SessionLocal
from models.document import Document
from models.version import Version
from models.node import Node


class DocumentService:

    def __init__(self):
        self.db = SessionLocal()

    def create_document(self, name):

        document = (
            self.db.query(Document)
            .filter(Document.name == name)
            .first()
        )

        if document:
            return document

        document = Document(name=name)

        self.db.add(document)
        self.db.commit()
        self.db.refresh(document)

        return document

    def create_version(self, document, version_name):

        version = Version(
            version_name=version_name,
            document=document
        )

        self.db.add(version)
        self.db.commit()
        self.db.refresh(version)

        return version

    def save_tree(self, root, version):

        for child in root.children:
            self._save_node(child, version, None)

    def _save_node(self, node, version, parent):

        db_node = Node(
            heading=node.heading,
            level=node.level,
            body=node.body,
            content_hash=node.content_hash,
            version=version,
            parent=parent
        )

        self.db.add(db_node)
        self.db.flush()

        for child in node.children:
            self._save_node(child, version, db_node)

    def commit(self):
        self.db.commit()

    def close(self):
        self.db.close()