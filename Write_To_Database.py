import sqlite3
from datetime import datetime

def insert_linux_log(log):

    date, time, hostname, process, message = log.match().groups()

    # Convert syslog date into a consistent timestamp.
    # Linux syslog entries do not contain a year.
    timestamp = datetime.strptime(
        f"2026 {date} {time}",
        "%Y %b %d %H:%M:%S"
    ).isoformat()

    conn = sqlite3.connect("b2b_logs.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Linux_server_Log (
            timestamp,
            hostname,
            process,
            message,
        )
        VALUES (?, ?, ?, ?)
    """, (
        timestamp,
        hostname,
        process.rstrip(":"),
        message.strip(),
    ))

    conn.commit()
    conn.close()