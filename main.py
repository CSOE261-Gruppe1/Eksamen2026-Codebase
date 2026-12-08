#impoterer Path from standard biblioteket pathlib
from pathlib import Path
#all the following imports are custom funktions/our files
#Impot the "Colors" class as CL from colors.py
from colors import Colors as CL
from SQL_Database_Setup import create_database
from RegEx_Logick import LogLineCheck, LinuxLog, APILog
from Write_To_Database import insert_linux_log, insert_API_log
from DatabaseSeach import searchDB
from WriteToFile import Safe_search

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
    lines = 0
    successlines = 0
    '''
    checks each line in the given log file and write's to the correct table
    if no correct table is found repots the failure and continues
    after all lines are checked, reports howm nau successful lines have writen
    out of the total number of lines.
    '''
    with open(LogPath, "r", encoding="utf=8") as File:
        print(CL.BLUE,"WRITING TO DATABASE", CL.RESET)
        for line in File:
            lines += 1

            log = LogLineCheck(line)

            if log.format() == LinuxLog:
                successlines +=1
                insert_linux_log(log)
                logformat = "LinuxLog"
            elif log.format() == APILog:
                successlines +=1
                insert_API_log(log)
                logformat = "APILog"
            else:
                print(CL.RED, log.format(), "Line ",lines, CL.RESET)
        print(CL.GREEN, successlines, "OUT OF", lines, CL.BLUE, "LINES HAS BEEN SUCCESFULLT WRITEN TO DATABASE", CL.RESET)
        print("=========================")
        if successlines > 0:
            Search_And_Save(logformat)


print(CL.BLUE,"INICIALISING DATABASE", CL.RESET)
create_database()
print(CL.BLUE,"INICIALISISATION OF DATABASE:",CL.GREEN, "DONE", CL.RESET)
print("=========================")
Log_file_path()