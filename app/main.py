from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

notes = []

class NoteCreate(BaseModel):
    text: str


@app.get("/health")

def health():
    return {"status": "ok"}

@app.get("/notes")

def getnotes():
    return notes

@app.post("/notes")

def postnotes(note:NoteCreate):
    notes.append(note)
    return note



