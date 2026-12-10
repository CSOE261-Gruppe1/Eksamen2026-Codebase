#impoterer Path from standard biblioteket pathlib
from pathlib import Path
#all the following imports are custom funktions/our files
#Impot the "Colors" class as CL from colors.py
from colors import Colors as CL
from SQL_Database_Setup import create_database
from RegEx_Logick import LogLineCheck, LinuxLog, APILog
from Write_To_Database import insert_linux_log, insert_API_log
from Database_Seach import searchDB
from Write_To_File import Safe_search

def Log_file_path():
    '''
    tager bruger inputtet filsti og tjekker om den findes
    og at der er en .log fil, der efter starter FindFileType fuktionen.Æ
    '''
    PathInput = True
    #starter et while loop til at få brugeren til at give den korrecte sti til deres .log fil
    while PathInput:

        #Logpath bruger en blanding af input og Path til at få en filsti fra brugeren
        #CL er er farver fra colors.py filen
        LogPath = Path(input(CL.CYAN + "Give path to Log file: " + CL.RESET))

        #bruger is_file til at tjekke om dne givet sti peger på en fil
        #bruger suffix til at sikre at den fil er en .log
        if LogPath.is_file() and LogPath.suffix == ".log":
            print(CL.GREEN, "File has been found", CL.RESET)
            #stopper while loop
            PathInput = False
            print("=========================")
            FindFileType(LogPath)
        else:
            print(CL.RED, "Invalid path or file type", CL.RESET)

def Search_And_Save(logformat):
    '''
    runs the seach funktion for the Database.
    when the user is done with searching ask if they want to save
    their seaches and results to a file.
    '''
    SaveToFile = True
    while SaveToFile:
        Search_History = searchDB(logformat)
        savequrry = input(CL.MAGENTA + "do you wont to save your searches? (y/n): " + CL.RESET)
        if savequrry.lower() == "y":
            print(CL.BLUE,"WRITING TO FILE", CL.RESET)
            Safe_search(Search_History)
            print(CL.BLUE,"DONE WRITING", CL.RESET)
            SaveToFile = False
        elif savequrry.lower() == "n":
            SaveToFile = False

def FindFileType(LogPath):
    '''
    checks each line in the given log file and write's to the correct table
    if no correct table is found repots the failure and continues
    after all lines are checked, reports howm nau successful lines have writen
    out of the total number of lines.
    '''

    events = []
    dangerapi = ["AUTHENTICATION_FAILED", "AUTHORIZATION_FAILED", "RATE_LIMIT_EXCEEDED"]
    lines = 0

    Authentication = 0
    Authorizastion = 0
    RateLimit = 0
    FailedSSH = 0
    Invaliduser = 0
    pamunix = 0
    successlines = 0
    LinuxLogCheck = False
    APILogCheck = False

    try:
        with open(LogPath, "r", encoding="utf-8") as File:
            print(CL.BLUE,"WRITING TO DATABASE", CL.RESET)
            for line in File:
                lines += 1

                log = LogLineCheck(line)

                if APILogCheck == True and LinuxLogCheck == True:
                    print(CL.RED, "File contains multiple Log formats", CL.RESET)
                    return

                if log.format() == LinuxLog:
                    LinuxLogCheck = True
                    success = insert_linux_log(log)
                    if success:
                        successlines +=1
                        #cheks if reason is dangerus
                        message = log.match().group("message")
                        if "Failed password" in message:
                            FailedSSH += 1
                        if "Invalid user" in message:
                            Invaliduser += 1
                        if "pam_unix(sudo:auth): authentication failure" in message:
                            pamunix += 1
                        logformat = "LinuxLog"

                elif log.format() == APILog:
                    APILogCheck = True
                    success = insert_API_log(log)
                    if success:
                        successlines +=1
                        #cheks if reason is dangerus
                        message = log.match().group("result")
                        if message ==dangerapi[0]:
                            Authentication += 1
                        elif message== dangerapi[1]:
                            Authorizastion += 1
                        elif message == dangerapi[2]:
                            RateLimit += 1
                        logformat = "APILog"

                else:
                    print(CL.RED, "Invalid log entry on line", lines, CL.RESET)
            print(CL.GREEN, successlines, "OUT OF", lines, CL.BLUE, "LINES HAS BEEN SUCCESFULLT WRITEN TO DATABASE", CL.RESET)
            print("=========================")
            if successlines > 0:
                if logformat == "APILog":
                    print(CL.RED, f"AUTHENTICATION_FAILED: {Authentication}")
                    print(f"AUTHORIZATION_FAILED: {Authorizastion}")
                    print(f"RATE_LIMIT_EXCEEDED: {RateLimit}", CL.RESET)
                elif logformat == "LinuxLog":
                    print(CL.RED, f"Login Failed: {FailedSSH}")
                    print(f" Invalid User: {Invaliduser}")
                    print(f"Failed sudo authentication: {pamunix}", CL.RESET)
                print("=========================")
                Search_And_Save(logformat)
            else:
                print(CL.RED, "Could not identify the log format.", CL.RESET)
    except (OSError, UnicodeDecodeError) as e:
        print(CL.RED, f"{e} has occyred", CL.RESET)


print(CL.BLUE,"INICIALISING DATABASE", CL.RESET)
create_database()
print(CL.BLUE,"INICIALISISATION OF DATABASE:",CL.GREEN, "DONE", CL.RESET)
print("=========================")
Log_file_path()