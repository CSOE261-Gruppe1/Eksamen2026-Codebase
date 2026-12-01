import time as tm

start = tm.time()
#impotere Path from standart biblioteket pathlib
from pathlib import Path
#Impotere Color class som CL fra colors.py filen
from colors import Colors as CL
from SQLDataBase import InisaliteDataBase
from RegExLogick import LogLineCheck, LinuxLog, APILog

logs = {}

LinuxBuffer = []
APIBuffer = []

#definere current working directory til ProgramFolder
ProgramFolder = Path.cwd()

def Log_file_path():
    PathInput = True
    #starter et while loop til at få brugeren til at give den correcte sti til deres .log fil
    while PathInput == True:

        #Logpath bruger en blaning af input og Path til at få en filsti fra brugeren
        #CL er er fraver fra colors.py filen
        LogPath = Path(input(CL.CYAN + "Give path to Log file: " + CL.RESET))

        #bruger is_file til at tjekke om dne givet sti peger på en fil
        #bruger suffix til at sikre at den fil er en .log
        if LogPath.is_file() and LogPath.suffix == ".log":
            print(CL.GREEN, "File has been found", CL.RESET)
            #stopper while loop
            PathInput = False
            FindFileType(LogPath)
        else:
            print(CL.RED, "Invalid path or file type", CL.RESET)

def FindFileType(LogPath):
    '''
    
    '''
    with open(LogPath, "r", encoding="utf=8") as File:
        for line in File:

            log = LogLineCheck(line)

            if log.format() == LinuxLog:
                print(f"\nLog type: {log.format().__name__}")

                for i, group in enumerate(log.match().groups(), start=1):
                    print(f"Group {i}: {group}")

            elif log.format() == APILog:
                print(f"\nLog type: {log.format().__name__}")
                
                for i, group in enumerate(log.match().groups(), start=1):
                    print(f"Group {i}: {group}")
            else:
                print(CL.RED, log.format(), CL.RESET)


#InisaliteDataBase()
Log_file_path()