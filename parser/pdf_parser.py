import fitz
import hashlib
import re


class PDFNode:
    def __init__(self, heading="", level=0, body="", parent=None):
        self.heading = heading
        self.level = level
        self.body = body
        self.parent = parent
        self.children = []

    @property
    def content_hash(self):
        return hashlib.sha256(
            (self.heading + self.body).encode("utf-8")
        ).hexdigest()

    def to_dict(self):
        return {
            "heading": self.heading,
            "level": self.level,
            "body": self.body.strip(),
            "content_hash": self.content_hash,
            "children": [c.to_dict() for c in self.children]
        }


def clean_text(text):
    replacements = {
        "ﬁ": "fi",
        "ﬂ": "fl",
        "ﬀ": "ff",
        "–": "-",
        "—": "-",
        "’": "'"
    }

    for k, v in replacements.items():
        text = text.replace(k, v)

    return text.strip()


def get_level(text, size, font):

    # Ignore document title (large bold text without numbering)
    if size >= 20 and not re.match(r'^\d', text):
        return None

    # Numbered headings
    if re.match(r'^\d+\.', text):

        dots = text.split(" ")[0].count(".")

        if dots == 0:
            return 1

        elif dots == 1:
            return 2

        else:
            return 3

    return None


def parse_pdf(pdf_path):

    doc = fitz.open(pdf_path)

    root = PDFNode("CT-200 Manual", level=0)

    stack = [root]

    for page in doc:

        blocks = page.get_text("dict")["blocks"]

        for block in blocks:

            if "lines" not in block:
                continue

            for line in block["lines"]:

                text = ""

                size = 11

                font = ""

                for span in line["spans"]:

                    text += span["text"]

                    size = span["size"]

                    font = span["font"]

                text = clean_text(text)

                if not text:
                    continue

                level = get_level(text, size, font)

                if level is not None:

                    node = PDFNode(
                        heading=text,
                        level=level
                    )

                    # Never remove the root node
                    while len(stack) > level + 1:
                        stack.pop()

                    parent = stack[-1]

                    node.parent = parent

                    parent.children.append(node)

                    stack.append(node)
                else:

                    if len(stack) > 1:
                        stack[-1].body += text + " "

    doc.close()

    return root