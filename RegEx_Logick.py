import re

API_pattern = re.compile(
    r"^timestamp=(?P<timestamp>[^|]+)\|"
    r"client_id=(?P<client_id>[^|]+)\|"
    r"source_ip=(?P<source_ip>[^|]+)\|"
    r"action=(?P<action>[^|]+)\|"
    r"request_id=(?P<request_id>[^|]+)"
    r"(?:\|order_id=(?P<order_id>[^|]+))?"
    r"(?:\|product_id=(?P<product_id>[^|]+))?"
    r"(?:\|quantity=(?P<quantity>-?\d+|[a-zA-Z]+))?"
    r"\|auth_status=(?P<auth_status>[^|]+)\|"
    r"result=(?P<result>[^|]+)"
    r"(?:\|reason=(?P<reason>[^|]+))?$"
)

Linux_pattern = re.compile(
    r"^(?P<date>[A-Z][a-z]{2}\s+\d{1,2}) "
    r"(?P<time>\d{2}:\d{2}:\d{2}) "
    r"(?P<hostname>\S+) "
    r"(?P<process>[\w.-]+(?:\[\d+\])?): "
    r"(?P<message>.*)$"
)

class LinuxLog:
    pass
class APILog:
    pass

class LogLineCheck:
    '''
    runs log lines through Regex rules and checks which type it is.
    Returns both Log Type and regex filter log in grubs.
    '''
    def __init__(self, log_string: str):
        self.log_string = log_string        

    def format(self) -> str:
        '''
        cheks and returns what system pattern the logs fits,
        and returns either LINUX or APPLICATION.
        there can only be returned a string.
        '''
        if Linux_pattern.match(self.log_string):
            return LinuxLog
        elif API_pattern.match(self.log_string):
            return APILog

        return None

    def match(self) -> re.Match[str] | None:
        '''
        returns the regex match string that contains multiple groubs of data.
        It can only return the regex match string or None.
        '''
        if p := Linux_pattern.match(self.log_string):
            return p
        elif p := API_pattern.match(self.log_string):
            return p

        return None