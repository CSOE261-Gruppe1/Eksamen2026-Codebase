import time as tm
start = tm.time()
from pathlib import Path
from colors import Colors as CL

logs = {}
PathInput = True

LinuxBuffer = []
APIBuffer = []

ProgramFolder = Path.cwd()

while PathInput == True:
    LogPath = Path(input(CL.CYAN + "Give path to Log file: " + CL.RESET))
    if LogPath.is_file() and LogPath.suffix == ".log":
        print(CL.GREEN, "File has been found", CL.RESET)
        PathInput = False
    else:
        print(CL.RED, "Invalid path or file", CL.RESET)
