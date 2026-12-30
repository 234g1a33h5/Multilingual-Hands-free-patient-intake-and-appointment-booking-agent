"""Synthetic appointment inventory; no patient identifiers stored."""
import os
import sqlite3
import uuid

SLOTS = {"S1": "Demo day, 09:00", "S2": "Demo day, 11:00", "S3": "Demo day, 15:00"}

def connect():
    db = sqlite3.connect(os.getenv("BOOKING_DB", "bookings.sqlite3"))
    db.execute("CREATE TABLE IF NOT EXISTS bookings (slot TEXT PRIMARY KEY, reference TEXT NOT NULL)")
    return db

def available():
    with connect() as db:
        taken = {row[0] for row in db.execute("SELECT slot FROM bookings")}
    return {k: v for k, v in SLOTS.items() if k not in taken}

def book(slot):
    if slot not in SLOTS:
        return None
    reference = uuid.uuid4().hex[:12]
    with connect() as db:
        try:
            db.execute("INSERT INTO bookings VALUES (?, ?)", (slot, reference))
        except sqlite3.IntegrityError:
            return None
    return reference
