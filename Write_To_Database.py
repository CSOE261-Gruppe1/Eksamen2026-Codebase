import sqlite3
from datetime import datetime
from SQL_Database_Setup import conn
from colors import Colors as CL

def insert_linux_log(log):
    '''
    validere linux log filen, opbygger et timestap og
    insætter logfilen ind i SQL databsen's Linux tabel.
    '''
    try:
        date, time, hostname, process, message = log.match().groups()
    except (ValueError, AttributeError) as e:
        print(CL.RED, f"Linux Log error: {e}")
        print("failed to extract groubs from log.match", CL.RESET)
        return

    try:
        # Convert syslog date into a consistent timestamp.
        # Linux syslog entries do not contain a year.
        timestamp = datetime.strptime(
            f"2026 {date} {time}",
            "%Y %b %d %H:%M:%S"
        ).isoformat()

    except ValueError as e:
        print(CL.RED, f"Linux Log Error {e}")
        print("failed to create timestamp", CL.RESET)
        return

    try:
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO LinuxLog (
                timestamp,
                hostname,
                process,
                message
            )VALUES (?, ?, ?, ?)""",(
                timestamp,
                hostname,
                process,
                message.strip()
            ))

        conn.commit()
        return True

    except sqlite3.IntegrityError as e:
        print(CL.RED, f"Linux database integrity error: {e}")
        print("Unique key duplicate!", CL.RESET)
        conn.rollback()

    except sqlite3.OperationalError as e:
        print(CL.RED, f"Linux database operational error: {e}")
        print("table or a column does not exist or" )
        print("the SQL syntax is incorrect.", CL.RESET)
        conn.rollback()

    except sqlite3.DatabaseError as e:
        print(CL.RED, f"Linux database error: {e}")
        print("unspecified database error has occured", CL.RESET)
        conn.rollback()

def insert_API_log(log):
    '''
    validere API log filen og insætter logfilen ind i SQL databsen's API tabel.
    '''
    try:
        timestamp, client_id, source_ip, action, request_id, order_id, product_id, quantity, auth_status, result, reason = log.match().groups()
    except (ValueError, AttributeError) as e:
        print(CL.RED, f"API Log error: {e}")
        print("failed to extract groubs from log.match", CL.RESET)
        return
    try:
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO APILog(
            timestamp,
            client_id,
            source_ip,
            action,
            request_id,
            order_id,
            product_id,
            quantity,
            auth_status,
            result,
            reason)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,(timestamp,
            client_id,
            source_ip,
            action,
            request_id,
            order_id,
            product_id,
            quantity,
            auth_status,
            result,
            reason))

        conn.commit()
        return True

    except sqlite3.IntegrityError as e:
        print(CL.RED, f"API database integrity error: {e}")
        print("Unique key duplicate!", CL.RESET)
        conn.rollback()

    except sqlite3.OperationalError as e:
        print(CL.RED, f"API database operational error: {e}")
        print("table or a column does not exist or" )
        print("the SQL syntax is incorrect.", CL.RESET)
        conn.rollback()

    except sqlite3.DatabaseError as e:
        print(CL.RED, f"API database error: {e}")
        print("unspecified database error has occured", CL.RESET)
        conn.rollback()