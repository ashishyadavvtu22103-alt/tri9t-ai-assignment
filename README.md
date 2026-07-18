# Tri9T AI Assignment

## Overview

This project implements a backend system for parsing PDF manuals, storing them in a SQLite database, exposing REST APIs using FastAPI, and providing AI-powered question answering.

## Tech Stack

- Python 3
- FastAPI
- SQLAlchemy
- SQLite
- PyMuPDF
- Groq API (Llama 3.1)
- Uvicorn

---

## Features

- PDF Parsing
- Hierarchical Document Tree
- SQLite Database
- Document API
- Node API
- Search API
- Selection API
- AI Question Answering
- Staleness Detection

---

## Project Structure

```
api/
database/
models/
parser/
services/
data/
main.py
requirements.txt
```

---

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Run

```bash
uvicorn main:app --reload
```

---

## API Endpoints

| Method | Endpoint                  |
| ------ | ------------------------- |
| GET    | /                         |
| GET    | /documents                |
| GET    | /nodes/{id}               |
| GET    | /search                   |
| POST   | /selection                |
| POST   | /generate                 |
| GET    | /staleness/{selection_id} |

---

## AI

The project uses the Groq API with the Llama 3.1 model for document question answering.

---

## Database

SQLite is used to store:

- Documents
- Versions
- Nodes
- Selections

---

## Author

Ashish Kumar
