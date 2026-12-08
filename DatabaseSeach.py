import sqlite3

# Import the database connection from the SQL_Database_Setup file.
# This allows for use the same in-memory database created elsewhere.
from SQL_Database_Setup import conn
# Import Colors class to print with colours in terminal output.
from colors import Colors as CL

def ShowAllLogs(table):
    cursor = conn.cursor()
    cursor.execute(f'SELECT * FROM "{table}"')

    results = cursor.fetchall()

    for row in results:
        print(row)

def searchDB(table):
    results = None
    searching = True

    """
    Searches through the in-memory SQLite3 database using user-defined seach
    conditions.
    Supports two log tables: APILog and LinuxLog.
    Users can enter one or multiple conditions separated by commas.
    """
    Search_History = {}
    # Define which tables and columns users are allowed to search.
    # only the tables and columns named are accepted.
    allowed_tables = {
        # API log table and its searchable columns
        "APILog": [
            "timestamp", "client_id", "source_ip", "action",
            "request_id", "order_id", "product_id", "quantity",
            "auth_status", "result", "reason"
        ],

        # Linux server log table and its searchable columns.
        "LinuxLog": [
            "timestamp", "hostname", "process", "message"
        ]
    }
    
    # Check whether the supplied table name exists in our allowlist.
    # This handle errors in database table names.
    if table not in allowed_tables:
        # Inform the user that the requested table is not permitted.
        print(CL.RED, "Invalid table!", CL.RESET)
        # Stop the function because the table cannot be searched.
        return
    
    # Use try to catch invalid user input and database errors.
    try:
        while searching:
            # Create a cursor using the existing database connection.
            # A cursor is used to execute SQL commands and retrieve their results
            cursor = conn.cursor()

            # Explain how multiple search conditions should be separated.
            print(CL.MAGENTA,"Separate search conditions with commas.")
            #Tells user how to access all Log Lines
            print(" Type 'all' to access all log lines")
            # Show the expected input format.
            print(" Format: column=value,column=value")
            # Gives an example of a valid search.
            print(" Example: client_id=123,auth_status=FAILED", CL.RESET)


            # Ask the user to enter their search criteria.
            # strip() removes unnecessary spaces.
            user_query = input("Search Query (or 'q' to quit):").strip(" ")

            if user_query.lower() == "q":
                searching = False
            elif user_query.lower() == "all":
                ShowAllLogs(table)
            else:

                # Create an list for SQL WHERE conditions.
                conditions = []

                # Create an list to hold the search values.
                parameters = []

                if not user_query:
                    # Check whether the user entered anything.
                    # An empty search would otherwise return every record in the table.
                    print(f"{CL.RED}search query is empty. {CL.RESET}")
                else:
                    # Split user input into individual conditions
                    # IE "hello,you" becomes ["hello", "you"]
                    search_terms = user_query.split(",")

                    # Loop through each individual search condition.
                    for term in search_terms:

                        # Check that the condition contains an equals sign.
                        if "=" not in term:
                            print(f"{CL.RED}Invalid search condition: {term} {CL.RESET}")
                        else:

                            # Split the condition into a column name and search value.
                            column, value = term.split("=", 1)

                            # removes unnecessary spacing.
                            column = column.strip()
                            value = value.strip()
                            # Validate column name
                            if column not in allowed_tables[table]:
                                print(f"{CL.RED}Invalid column: {column} {CL.RESET}")
                                continue
                            # checks if there is an actual value
                            elif not value:
                                print(f"{CL.RED}Missing value for: {column} {CL.RESET}")
                                continue
                            else:
                                # LIKE allows partial text matching
                                conditions.append(f'"{column}" LIKE ?')
                                parameters.append(value)

                                # Construct SQL query
                                query = f"""
                                    SELECT *
                                    FROM "{table}"
                                    WHERE {" AND ".join(conditions)}
                                    ORDER BY timestamp DESC
                                """

                                # Execute the SQL query using the parameters.
                                cursor.execute(query, parameters)

                                # fetchall() returns the records as a list of tuples.
                                results = cursor.fetchall()

                                Search_History[term] = {}

                                # checks if there is a result then displays it.
                        if results:
                            print(CL.GREEN, f"Found {len(results)} results:", CL.RESET)

                            for row in results:
                                unique_key = row[0]
                                Search_History[term][unique_key] = row[1:]
                                print(row)
                        else:
                            print(CL.RED, "No matching results found.", CL.RESET)

        return Search_History

    except ValueError as e:
        print(CL.RED, f"Search error: {e}", CL.RESET)

    except sqlite3.Error as e:
        print(CL.RED, f"Database error: {e}", CL.RESET)
