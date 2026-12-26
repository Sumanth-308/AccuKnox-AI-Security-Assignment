import csv
import sqlite3


# Assumptions:
# 1. The input file is named users.csv.
# 2. The CSV contains name and email columns.
# 3. Email addresses must be unique in the database.
# 4. Records with missing or invalid information are skipped.
# 5. Existing records are preserved when the program runs again.


def read_csv():
    users = []
    skipped_count = 0

    try:
        with open("users.csv", "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                print("CSV file has no column headers.")
                return None, 0

            # Normalize column names to handle different capitalization
            reader.fieldnames = [
                field.strip().lower() for field in reader.fieldnames
            ]

            if not {"name", "email"}.issubset(reader.fieldnames):
                print("CSV must contain name and email columns.")
                return None, 0

            for row in reader:
                name = (row.get("name") or "").strip()
                email = (row.get("email") or "").strip()

                # Basic email format validation
                if (
                    not name
                    or not email
                    or email.count("@") != 1
                    or "." not in email.split("@")[1]
                ):
                    print("Skipping a record with missing or invalid information.")
                    skipped_count += 1
                    continue

                users.append((name, email))

        print("\nCSV data read successfully!")
        print("Valid records found:", len(users))
        print("Invalid records skipped:", skipped_count)

        return users, skipped_count

    except FileNotFoundError:
        print("users.csv file not found.")
        return None, 0

    except (OSError, csv.Error) as error:
        print("Error reading CSV file:", error)
        return None, 0


def save_to_database(users):
    connection = sqlite3.connect("users.db")

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)

        inserted_count = 0
        duplicate_count = 0

        for name, email in users:
            cursor.execute("""
                INSERT OR IGNORE INTO users (name, email)
                VALUES (?, ?)
            """, (name, email))

            if cursor.rowcount == 1:
                inserted_count += 1
            else:
                duplicate_count += 1

        connection.commit()

        print("\nDatabase operation completed.")
        print("New records inserted:", inserted_count)
        print(
            "Skipped because already present in database "
            "or repeated in CSV:",
            duplicate_count
        )

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


def display_users():
    connection = sqlite3.connect("users.db")

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM users")
        records = cursor.fetchall()

        print("\nUsers stored in SQLite:\n")

        for record in records:
            print("ID:", record[0])
            print("Name:", record[1])
            print("Email:", record[2])
            print("-" * 35)

        print("Total users in database:", len(records))

    finally:
        connection.close()


def main():
    users, skipped_count = read_csv()

    if users is None:
        return

    try:
        save_to_database(users)
        display_users()

    except sqlite3.Error as error:
        print("Database error:", error)


if __name__ == "__main__":
    main()