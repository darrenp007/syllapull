from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException

#lets browser call python from astro
from fastapi.middleware.cors import CORSMiddleware 
from backend.puzzles import puzzles

#lets me describe a guess and set rules
from pydantic import BaseModel, Field #

from backend.validation import validate
from backend.similarity import calculate_scores
from backend.gamecheck import count_landed, check_win

import uuid
player_id = str(uuid.uuid4())

app = FastAPI()


"""
allows astro page to request puzzle from python
because they have different origins
"""
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4321", "http://127.0.0.1:4321"],
    allow_methods=["GET","POST"],
)


@app.get("/api/puzzle")
def get_daily_puzzle():
    today = datetime.now(timezone.utc).date().isoformat()
    words = puzzles.get(today)

    if words is None:
        raise HTTPException(status_code=404, detail="No puzzle scheduled for today.")

    return {"puzzleID": today, "words": words}

#describes what incoming guess must contain
class GuessRequest(BaseModel):
    puzzleID: str

    #exactly 3 words
    anchors: list[str] = Field(min_length=3, max_length=3)

@app.post("/api/guess")
def guess(guess_data: GuessRequest):
    guesses=guess_data.anchors
    puzzle_id=guess_data.puzzleID

    daily_puzzle=get_daily_puzzle()

    #checks for expired puzzle
    if puzzle_id != daily_puzzle["puzzleID"]:
        raise HTTPException(
            status_code=409,
            detail="Puzzle expired. Refresh the page."
        )

    #validate and clean guesses
    guesses=validate(guesses,daily_puzzle)

    #calculate similarity scores
    results=calculate_scores(guesses,daily_puzzle["words"])

    counts=count_landed(results)

    did_win=check_win(counts)

    return {
        "results":results,
        "counts":counts,
        "did_win":did_win
    }

    

#.\backend\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload