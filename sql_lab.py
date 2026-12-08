
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("support_lab.db")

QUERIES = {
    "1": (
        "All active users",
        """
        SELECT *
        FROM users
        WHERE status = 'ACTIVE'
        """
    ),
    "2": (
        "Failed login attempts",
        """
        SELECT *
        FROM app_events
        WHERE event_type = 'LOGIN'
        AND status_code != 200
        """
    ),
    "3": (
        "Error counts by HTTP status code",
        """
        SELECT status_code, COUNT(*) AS total_errors
        FROM app_events
        WHERE status_code >= 400
        GROUP BY status_code
        ORDER BY total_errors DESC
        """
    ),
    "4": (
        "User course enrolments",
        """
        SELECT u.username, c.course_name, e.enrollment_status
        FROM enrollments e
        JOIN users u ON e.user_id = u.user_id
        JOIN courses c ON e.course_id = c.course_id
        """
    ),
    "5": (
        "Users without enrolments",
        """
        SELECT u.username, u.email
        FROM users u
        LEFT JOIN enrollments e ON u.user_id = e.user_id
        WHERE e.enrollment_id IS NULL
        """
    ),
    "6": (
        "Duplicate email addresses",
        """
        SELECT email, COUNT(*) AS total
        FROM users
        GROUP BY email
        HAVING COUNT(*) > 1
        """
    ),
    "7": (
        "Duplicate user-course enrolments",
        """
        SELECT user_id, course_id, COUNT(*) AS total
        FROM enrollments
        GROUP BY user_id, course_id
        HAVING COUNT(*) > 1
        """
    ),
    "8": (
        "Repeated errors by user",
        """
        SELECT user_id, event_type, status_code,
               COUNT(*) AS error_count
        FROM app_events
        WHERE status_code >= 400
        GROUP BY user_id, event_type, status_code
        ORDER BY error_count DESC
        """
    ),
    "9": (
        "Latest five application events",
        """
        SELECT *
        FROM app_events
        ORDER BY event_time DESC
        LIMIT 5
        """
    ),
    "10": (
        "Query execution plan",
        """
        EXPLAIN QUERY PLAN
        SELECT *
        FROM app_events
        WHERE user_id = 2
        """
    ),
}


def run_query(choice):
    if not DB_PATH.exists():
        print("Database not found. Run database_setup.py first.")
        return

    title, sql = QUERIES[choice]

    try:
        with sqlite3.connect(DB_PATH) as connection:
            connection.row_factory = sqlite3.Row

            # Read-only connection prevents accidental database changes.
            connection.execute("PRAGMA query_only = ON")

            cursor = connection.execute(sql)
            rows = cursor.fetchall()

            print(f"\n--- {title} ---")

            if not rows:
                print("No records found.")
                return

            columns = rows[0].keys()
            print(" | ".join(columns))
            print("-" * 70)

            for row in rows:
                print(" | ".join(
                    str(row[column]) if row[column] is not None
                    else "NULL"
                    for column in columns
                ))

            print(f"\nTotal rows: {len(rows)}")

    except sqlite3.Error as error:
        print(f"Database error: {error}")


def main():
    print("\n================================")
    print("    SQL INVESTIGATION LAB")
    print("================================")

    while True:
        print("\nChoose an investigation:")

        for key, (title, _) in QUERIES.items():
            print(f"{key}. {title}")

        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "0":
            print("Exiting SQL Investigation Lab.")
            break

        if choice not in QUERIES:
            print("Invalid choice. Please try again.")
            continue

        run_query(choice)


if __name__ == "__main__":
    main()
