class LogParsingError(Exception):
    """Base exception for errors raised while parsing log lines."""
    def __init__(self, line_number: int, message: str):
        self.line_number = line_number
        super().__init__(f"Line {line_number}: {message}")


class CorruptedTimestampError(LogParsingError):
    """Raised when a log timestamp does not match the expected strftime mask."""
    pass
