import sqlite3
from datetime import datetime

DB_NAME = "rabota_v_karmane.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telegram_id INTEGER UNIQUE,
        username TEXT,
        full_name TEXT,
        profession TEXT,
        city TEXT,
        about TEXT,
        created_at TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT,
        platform TEXT,
        payment TEXT,
        link TEXT,
        category TEXT,
        created_at TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS portfolio (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        title TEXT,
        description TEXT,
        link TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subscriptions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        start_date TEXT,
        end_date TEXT,
        status TEXT DEFAULT 'inactive',
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS applications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        job_id INTEGER,
        created_at TEXT,
        status TEXT DEFAULT 'new',
        FOREIGN KEY(user_id) REFERENCES users(id),
        FOREIGN KEY(job_id) REFERENCES jobs(id)
    )
    """)

    conn.commit()
    conn.close()


def add_user(telegram_id, username, full_name):
    conn = get_connection()
    conn.execute("""
    INSERT OR IGNORE INTO users
    (telegram_id, username, full_name, created_at)
    VALUES (?, ?, ?, ?)
    """, (telegram_id, username, full_name,
          datetime.now().isoformat()))
    conn.commit()
    conn.close()


def get_user(telegram_id):
    conn = get_connection()
    user = conn.execute(
        "SELECT * FROM users WHERE telegram_id = ?",
        (telegram_id,)
    ).fetchone()
    conn.close()
    return user


def add_job(title, description, platform, payment, link, category):
    conn = get_connection()
    conn.execute("""
    INSERT INTO jobs
    (title, description, platform, payment, link, category, created_at)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        title, description, platform, payment,
        link, category, datetime.now().isoformat()
    ))
    conn.commit()
    conn.close()


def get_jobs(limit=20):
    conn = get_connection()
    jobs = conn.execute(
        "SELECT * FROM jobs ORDER BY id DESC LIMIT ?",
        (limit,)
    ).fetchall()
    conn.close()
    return jobs


def save_profile(telegram_id, profession, city, about):
    conn = get_connection()
    conn.execute("""
    UPDATE users
    SET profession = ?, city = ?, about = ?
    WHERE telegram_id = ?
    """, (profession, city, about, telegram_id))
    conn.commit()
    conn.close()


def init_database():
    init_db()
