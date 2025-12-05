from fastapi import FastAPI
import sqlite3

app = FastAPI()

def get_db():
    return sqlite3.connect("memory_db.sqlite")

@app.post("/store")
def store(user_id: str, key: str, value: str):
    db = get_db()
    db.execute("INSERT INTO memory VALUES(?, ?, ?)", (user_id, key, value))
    db.commit()
    return {"status": "stored"}

@app.get("/get")
def get(user_id: str):
    db = get_db()
    cur = db.execute("SELECT key, value FROM memory WHERE user_id=?", (user_id,))
    return {"memory": dict(cur.fetchall())}
