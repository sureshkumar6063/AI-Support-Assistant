
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("support_lab.db")


def create_database():
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    # Reset only this fictional training database.
    cursor.executescript("""
    DROP TABLE IF EXISTS app_events;
    DROP TABLE IF EXISTS enrollments;
    DROP TABLE IF EXISTS courses;
    DROP TABLE IF EXISTS users;

    CREATE TABLE users (
        user_id INTEGER PRIMARY KEY,
        username TEXT NOT NULL,
        email TEXT NOT NULL,
        status TEXT NOT NULL
    );

    CREATE TABLE courses (
        course_id INTEGER PRIMARY KEY,
        course_name TEXT NOT NULL,
        status TEXT NOT NULL
    );

    CREATE TABLE enrollments (
        enrollment_id INTEGER PRIMARY KEY,
        user_id INTEGER NOT NULL,
        course_id INTEGER NOT NULL,
        enrollment_status TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(user_id),
        FOREIGN KEY (course_id) REFERENCES courses(course_id)
    );

    CREATE TABLE app_events (
        event_id INTEGER PRIMARY KEY,
        user_id INTEGER,
        event_type TEXT NOT NULL,
        status_code INTEGER,
        error_message TEXT,
        event_time TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(user_id)
    );
    """)

    users = [
        (1, "arun", "arun@example.com", "ACTIVE"),
        (2, "priya", "priya@example.com", "ACTIVE"),
        (3, "kiran", "kiran@example.com", "INACTIVE"),
        (4, "meena", "meena@example.com", "ACTIVE"),
        (5, "ravi", "ravi@example.com", "ACTIVE"),
        (6, "ravi2", "ravi@example.com", "ACTIVE"),
    ]

    courses = [
        (101, "Database Fundamentals", "ACTIVE"),
        (102, "Cloud Computing", "ACTIVE"),
        (103, "Python Programming", "ACTIVE"),
        (104, "Networking Basics", "INACTIVE"),
    ]

    enrollments = [
        (1, 1, 101, "ENROLLED", "2026-12-01 09:00:00"),
        (2, 1, 102, "ENROLLED", "2026-12-02 10:00:00"),
        (3, 2, 101, "ENROLLED", "2026-12-02 11:00:00"),
        (4, 2, 103, "PENDING", "2026-12-03 12:00:00"),
        (5, 3, 102, "ENROLLED", "2026-12-03 13:00:00"),
        (6, 4, 101, "ENROLLED", "2026-12-04 14:00:00"),
        (7, 4, 101, "ENROLLED", "2026-12-04 14:05:00"),
        (8, 5, 103, "ENROLLED", "2026-12-05 15:00:00"),
    ]

    events = [
        (1, 1, "LOGIN", 200, None, "2026-12-08 08:00:00"),
        (2, 2, "LOGIN", 401, "Invalid authentication token",
         "2026-12-08 08:05:00"),
        (3, 2, "LOGIN", 401, "Invalid authentication token",
         "2026-12-08 08:06:00"),
        (4, 3, "LOGIN", 403, "Account inactive",
         "2026-12-08 08:10:00"),
        (5, 4, "COURSE_LOAD", 500, "Internal application error",
         "2026-12-08 08:15:00"),
        (6, 4, "COURSE_LOAD", 500, "Internal application error",
         "2026-12-08 08:16:00"),
        (7, 5, "DATABASE", 503, "Database connection timeout",
         "2026-12-08 08:20:00"),
        (8, 1, "COURSE_LOAD", 200, None,
         "2026-12-08 08:25:00"),
        (9, None, "SYSTEM", 500, "Unexpected system exception",
         "2026-12-08 08:30:00"),
    ]

    cursor.executemany(
        "INSERT INTO users VALUES (?, ?, ?, ?)", users
    )

    cursor.executemany(
        "INSERT INTO courses VALUES (?, ?, ?)", courses
    )

    cursor.executemany(
        "INSERT INTO enrollments VALUES (?, ?, ?, ?, ?)",
        enrollments
    )

    cursor.executemany(
        "INSERT INTO app_events VALUES (?, ?, ?, ?, ?, ?)",
        events
    )

    connection.commit()
    connection.close()

    print("Training database created successfully!")
    print(f"Database location: {DB_PATH}")


if __name__ == "__main__":
    create_database()
