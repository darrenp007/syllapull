from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException

from fastapi.middleware.cors import CORSMiddleware

from backend.puzzles import puzzles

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

    return {"puzzleId": today, "words": words}

@app.post("/api/guess")
def guess(guess1,guess2,guess3):
    pass