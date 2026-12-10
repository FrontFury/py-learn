import random
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

notes = [
    {
        "id": 1,
        "term": "list",
        "definition": "An ordered, mutable collection of items.",
        "js_equivalent": "array",
        "tags": ["python", "data-structures"],
        "learned": True,
    },
    {
        "id": 2,
        "term": "dictionary",
        "definition": "A collection of unordered key-value pairs.",
        "js_equivalent": "object",
        "tags": ["python", "data-structures"],
        "learned": True,
    },
    {
        "id": 3,
        "term": "f-string",
        "definition": "A string literal prefixed with 'f' that evaluates expressions inside curly braces.",
        "js_equivalent": "template literal",
        "tags": ["python", "strings"],
        "learned": False,
    },
    {
        "id": 4,
        "term": "def",
        "definition": "The keyword used to define a reusable block of code.",
        "js_equivalent": "function",
        "tags": ["python", "functions"],
        "learned": False,
    },
]

class Note(BaseModel):
    term: str
    definition: str
    js_equivalent: str | None = None
    tags: list[str] = []
    learned: bool = False

class NoteUpdate(BaseModel):
    term: str | None = None
    definition: str | None = None
    js_equivalent: str | None = None
    tags: list[str] | None = None
    learned: bool | None = None

@app.get("/")
async def root():
    return {"message": "Learning Notebook API is running!"}

@app.get("/terms")
def get_terms(tag: str | None = None , q: str | None = None):  #QUERY PARAMETER
    result = []
    for note in notes:
        if tag and tag not in note["tags"]:
            continue
        if q and q.lower() not in note["term"].lower():
            continue
        result.append(note)
    return result

@app.get("/terms/random")
def random_term():
    if len(notes) == 0:
        raise HTTPException(status_code=404, detail="No terms yet")
    return random.choice(notes)

@app.get("/terms/{term_id}")
async def get_term(term_id: int):
    for note in notes:
        if note["id"] == term_id:
            return note
    raise HTTPException(status_code=404, detail="Term not found.")

@app.post("/terms",status_code=201)
async def create_term(note: Note):
    for existing in notes:
        if existing["term"].lower() == note.term.lower():
            raise HTTPException(status_code=409, detail="Term already exists.")
    new_id =  1
    for existing in notes:
        if existing["id"] >= new_id:
            new_id = existing["id"] + 1
    new_note = {"id": new_id}
    new_note.update(note.model_dump())
    notes.append(new_note)
    return new_note

@app.patch("/terms/{term_id}")
async def update_term(term_id: int, changes: NoteUpdate):
    for note in notes:
        if note["id"] == term_id:
            note.update(changes.model_dump(exclude_unset=True))
            return note
    raise HTTPException(status_code=404, detail="Term not found.")


@app.delete("/terms/{term_id}",status_code=204)
async def delete_term(term_id: int):
    for note in notes:
        if note["id"] == term_id:
            notes.remove(note)
            return {"message": "Term deleted successfully."}
        raise HTTPException(status_code=404, detail="Term not found.")

@app.get("/stats")
def get_stats():
    learned = 0
    by_tag = {}
    for note in notes:
        if note["learned"]:
            learned += 1
        for tag in note["tags"]:
            by_tag[tag] = by_tag.get(tag, 0) + 1
    return {"total": len(notes), "learned": learned, "by_tag": by_tag}