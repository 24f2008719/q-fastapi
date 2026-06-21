# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "fastapi",
#   "uvicorn",
# ]
# ///

import csv
from pathlib import Path
from typing import List, Optional

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS for GET requests from any origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

CSV_PATH = Path(__file__).parent / "q-fastapi.csv"


def load_students():
    students = []
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            students.append(
                {
                    "studentId": int(row["studentId"]),
                    "class": row["class"],
                }
            )
    return students


# Load once at startup; CSV order is preserved
STUDENTS = load_students()


@app.get("/api")
async def get_students(class_: Optional[List[str]] = Query(default=None, alias="class")):
    if class_:
        allowed = set(class_)
        filtered = [s for s in STUDENTS if s["class"] in allowed]
        return {"students": filtered}
    return {"students": STUDENTS}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
