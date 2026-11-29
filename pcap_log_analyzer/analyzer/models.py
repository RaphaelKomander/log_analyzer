from datetime import datetime

class LogEntry:
    total_entries_created = 0  # Class variable to track state across instances

    def __init__(self, timestamp: datetime, level: str, message: str):
        self.timestamp = timestamp
        self.level = level.upper()
        self.message = message
        LogEntry.total_entries_created += 1

    def __str__(self) -> str:
        return f"[{self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}] {self.level}: {self.message}"


class ErrorLogEntry(LogEntry):
    def __init__(self, timestamp: datetime, message: str, error_code: int = 500):
        super().__init__(timestamp, "ERROR", message)
        self.error_code = error_code


class SecurityLogEntry(LogEntry):
    def __init__(self, timestamp: datetime, message: str, ip_address: str = "0.0.0.0"):
        super().__init__(timestamp, "SECURITY", message)
        self.ip_address = ip_address
