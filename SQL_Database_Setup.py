import sqlite3

DATABASE = ":memory:"

def create_database():
    """Create the SQLite database and its tables."""

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Enable foreign key support
    cursor.execute("PRAGMA foreign_keys = ON")

    # API log table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS API_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            client_id TEXT NOT NULL,
            source_ip TEXT NOT NULL,
            action TEXT NOT NULL,
            request_id TEXT NOT NULL UNIQUE,
            order_id TEXT,
            product_id TEXT,
            quantity INTEGER,
            auth_status TEXT NOT NULL,
            result TEXT NOT NULL,
            reason TEXT
        )
    """)

    # Linux server log table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Linux_server_Log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            hostname TEXT NOT NULL,
            process TEXT NOT NULL,
            message TEXT,
            raw_log TEXT NOT NULL
        )
    """)

    # Indexes to make searching faster
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_api_timestamp
        ON API_log(timestamp)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_api_source_ip
        ON API_log(source_ip)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_linux_timestamp
        ON Linux_server_Log(timestamp)
    """)

    conn.commit()
    conn.close()