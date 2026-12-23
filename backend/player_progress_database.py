import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).with_name("game.db")

conn=sqlite3.connect(DB_PATH)
cursor=conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS daily_progress (' \
'PlayerID TEXT NOT NULL, PuzzleID TEXT NOT NULL, ' \
'Attempts INTEGER NOT NULL DEFAULT 0, Won INTEGER NOT NULL DEFAULT 0, ' \
'PRIMARY KEY(PlayerID, PuzzleID))'
)
conn.close()


def create_player_progress(player_id, puzzle_id):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.execute("""
            INSERT INTO daily_progress (PlayerID, PuzzleID)
            VALUES(?,?)
            ON CONFLICT (PlayerID, PuzzleID) DO NOTHING
            """, (player_id, puzzle_id))
        conn.commit()

def get_player_progress(player_id, puzzle_id):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        return conn.execute("""
            SELECT Attempts,Won FROM daily_progress
            WHERE PlayerID = ? AND PuzzleID = ?
            """, (player_id, puzzle_id)
        ).fetchone()

def update_player_progress(player_id, puzzle_id, did_win):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        progress = conn.execute("""
            UPDATE daily_progress
            SET Attempts = Attempts + 1, Won = ?
            WHERE PlayerID = ? AND PuzzleID = ?
            AND Attempts < 5 AND Won = 0
            RETURNING Attempts, Won
            """, (did_win, player_id, puzzle_id)
        ).fetchone()

        conn.commit()

        return progress