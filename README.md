
# LogFile Handler

## Description
A pyhton programs that take .log files and read line by line to confirm what type of Log's are present, then write those lines to an in memory sqlite3 database, where they can be searched through.
## Features
- Automation count common but note worthy warnings
- verify all log lines and informs if line is not a fitting log line
- separate log line into individual groups and write to database
- in memory database can be switched to .db file database by changing line 3 in "SQL_Database:Setup.py"
- automatic error handeling for both user input and possible errors in program.
## Requirements

- Python 3.13
### Python Libraries

The project uses the following libraries:

| Library  | Purpose                     |
| -------- | --------------------------- |
| pathlib  | File and directory handling |
| sqlite3  | Database management         |
| datetime | Date and time handling      |
| re       | expressions                 |
## Installation

1. Clone or download the project.
2. Make sure Python is installed.
## Usage

Run the following command from the project directory: `python main.py`

