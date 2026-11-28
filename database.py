import sqlite3

from config import DATABASE_PATH


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            employee_id TEXT PRIMARY KEY,
            employee_name TEXT NOT NULL,
            department TEXT,
            laptop_brand TEXT,
            laptop_model TEXT,
            serial_number TEXT,
            laptop_status TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS support_tickets (
            ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id TEXT NOT NULL,
            issue_description TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT DEFAULT 'Open',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
        )
    """)

    sample_employees = [
        ("EMP101", "Rahul Sharma", "IT", "Dell", "Latitude 5420", "DELL-5420-001", "Active"),
        ("EMP102", "Priya Das", "Finance", "HP", "EliteBook 840", "HP-840-002", "Active"),
        ("EMP103", "Amit Roy", "HR", "Lenovo", "ThinkPad E14", "LEN-E14-003", "Under Maintenance"),
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO employees (
            employee_id, employee_name, department,
            laptop_brand, laptop_model, serial_number, laptop_status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, sample_employees)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    initialize_database()
    print("Database initialized successfully.")
