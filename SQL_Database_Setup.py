import sqlite3
from colors import Colors as CL

DATABASE = ":memory:"
conn = sqlite3.connect(DATABASE)

def create_database():
    '''
    
    '''
    """Create the SQLite database and its tables."""

    cursor = conn.cursor()

    # Enable foreign key support
    cursor.execute("PRAGMA foreign_keys = ON")
    print("16,67%")

    # API log table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS APILog (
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
    print("33,33%")
    # Linux server log table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS LinuxLog (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            hostname TEXT NOT NULL,
            process TEXT NOT NULL,
            message TEXT
        )
    """)
    print("50%")
    # Indexes to make searching faster
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_api_timestamp
        ON APILog(timestamp)
    """)
    print("66,67%")
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_api_source_ip
        ON APILog(source_ip)
    """)
    print("83,34%")
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_linux_timestamp
        ON LinuxLog(timestamp)
    """)
    print("100%")
    conn.commit()