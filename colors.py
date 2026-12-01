class Colors:
    '''
    en classe fylt med forskellige terminal farver.
    dette hjælper med at gøre print's og input's mere læselig
    og hjælper med at finde forskellen på forskellige funktioner
    af prints, fx error, warning eller succes.
    '''
    # Reset
    RESET = "\033[0m"       # Resets all formatting to default

    # Regular colors
    BLACK = "\033[30m"      # Dark text / low emphasis
    RED = "\033[31m"        # Errors / failures
    GREEN = "\033[32m"      # Success / completed operations
    YELLOW = "\033[33m"     # Warnings / potential issues
    BLUE = "\033[34m"       # Informational messages / details
    MAGENTA = "\033[35m"    # Special events / section headers
    CYAN = "\033[36m"       # General information / status updates / User Input
    WHITE = "\033[37m"      # Default-looking bright text
    GREY = "\033[90m"       # Debug messages / less important information

    # Bright colors
    BRED = "\033[91m"       # Critical errors / severe failures
    BGREEN = "\033[92m"     # Successful operations / confirmations
    BYELLOW = "\033[93m"    # Important warnings / attention needed
    BBLUE = "\033[94m"      # Highlighted information / important details
    BMAGENTA = "\033[95m"   # Important headers / special events
    BCYAN = "\033[96m"      # Highlighted status updates / progress
    BWHITE = "\033[97m"     # High-contrast text / emphasis

    # Text formatting
    BOLD = "\033[1m"        # Emphasize important text
    DIM = "\033[2m"         # De-emphasize secondary information
    UNDERLINE = "\033[4m"   # Highlight labels / titles