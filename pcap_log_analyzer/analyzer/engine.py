import os
import json
import platform
from datetime import datetime
from typing import Iterator

from .decorators import audit_timer
from .exceptions import LogParsingError, CorruptedTimestampError
from .models import LogEntry, ErrorLogEntry, SecurityLogEntry

TIMESTAMP_FORMAT = "%Y-%m-%d %H:%M:%S"
VALID_LEVELS = {"INFO", "WARNING", "ERROR", "SECURITY"}


def parse_log_line(line: str, line_number: int) -> LogEntry:
    """Parses a single raw log string into the appropriate LogEntry instance."""
    parts = [part.strip() for part in line.split("|")]

    if len(parts) < 3:
        raise LogParsingError(line_number, f"Expected at least 3 pipe-separated fields, got {len(parts)}")

    raw_timestamp, level, *payload = parts

    # 1. Parse timestamp (PCAP Module 1: datetime.strptime & Module 2: raise ... from)
    try:
        timestamp = datetime.strptime(raw_timestamp, TIMESTAMP_FORMAT)
    except ValueError as exc:
        raise CorruptedTimestampError(
            line_number, f"Invalid timestamp '{raw_timestamp}'"
        ) from exc

    # 2. Validate log level
    normalized_level = level.upper()
    if normalized_level not in VALID_LEVELS:
        raise LogParsingError(line_number, f"Unrecognized log level '{level}'")

    # 3. Instantiate specialized subclasses (PCAP Module 3: Inheritance & Polymorphism)
    if normalized_level == "ERROR":
        if len(payload) == 2 and payload[0].isdigit():
            return ErrorLogEntry(timestamp, message=payload[1], error_code=int(payload[0]))
        return ErrorLogEntry(timestamp, message=" | ".join(payload))

    if normalized_level == "SECURITY":
        if len(payload) == 2:
            return SecurityLogEntry(timestamp, message=payload[1], ip_address=payload[0])
        return SecurityLogEntry(timestamp, message=" | ".join(payload))

    return LogEntry(timestamp, level=normalized_level, message=" | ".join(payload))


def stream_logs(filepath: str, error_sink: list[str] | None = None) -> Iterator[LogEntry]:
    """Generator that reads a log file line-by-line and yields valid LogEntry objects."""
    filename = os.path.basename(filepath)

    # PCAP Module 4: Text stream reading via context manager & enumerate()
    with open(filepath, mode="r", encoding="utf-8") as file:
        for line_number, raw_line in enumerate(file, start=1):
            stripped = raw_line.strip()
            if not stripped:
                continue

            try:
                yield parse_log_line(stripped, line_number)
            except LogParsingError as err:
                # Catches both LogParsingError and its subclass CorruptedTimestampError
                if error_sink is not None:
                    error_sink.append(f"[{filename}] {err}")


@audit_timer
def generate_audit_report(input_dir: str, output_file: str) -> None:
    """Scans input_dir, streams all .log files, filters alerts, and writes JSON output."""
    if not os.path.isdir(input_dir):
        raise FileNotFoundError(f"Input directory does not exist: {input_dir}")

    all_entries: list[LogEntry] = []
    parsing_warnings: list[str] = []

    # 1. Discover .log files using os.listdir() (PCAP Module 1: os module)
    log_files = sorted(
        f for f in os.listdir(input_dir)
        if os.path.isfile(os.path.join(input_dir, f)) and f.endswith(".log")
    )

    # 2. Consume the generator lazily across every discovered file
    for filename in log_files:
        filepath = os.path.join(input_dir, filename)
        for entry in stream_logs(filepath, error_sink=parsing_warnings):
            all_entries.append(entry)

    # 3. Isolate critical alerts using filter() + lambda + isinstance() (PCAP Modules 3 & 4)
    critical_entries = list(
        filter(lambda e: isinstance(e, (ErrorLogEntry, SecurityLogEntry)), all_entries)
    )

    # 4. Calculate log timespan using timedelta (PCAP Module 1: datetime arithmetic)
    if all_entries:
        timestamps = [entry.timestamp for entry in all_entries]
        min_ts, max_ts = min(timestamps), max(timestamps)
        duration = max_ts - min_ts  # Produces a datetime.timedelta object
        timespan_info = {
            "start": min_ts.strftime(TIMESTAMP_FORMAT),
            "end": max_ts.strftime(TIMESTAMP_FORMAT),
            "duration_seconds": duration.total_seconds(),
        }
    else:
        timespan_info = {"start": None, "end": None, "duration_seconds": 0.0}

    # 5. Assemble audit payload with platform metadata (PCAP Module 1: platform module)
    sys_info = platform.uname()
    report = {
        "generated_at": datetime.now().strftime(TIMESTAMP_FORMAT),
        "host_environment": {
            "system": sys_info.system,
            "node": sys_info.node,
            "python_version": platform.python_version(),
        },
        "summary": {
            "files_scanned": len(log_files),
            "total_valid_entries": LogEntry.total_entries_created,
            "critical_alerts_count": len(critical_entries),
            "corrupted_lines_skipped": len(parsing_warnings),
            "timespan": timespan_info,
        },
        "critical_alerts": [
            {
                "timestamp": item.timestamp.strftime(TIMESTAMP_FORMAT),
                "level": item.level,
                "message": item.message,
                **(
                    {"error_code": item.error_code}
                    if isinstance(item, ErrorLogEntry)
                    else {"ip_address": item.ip_address}
                ),
            }
            for item in critical_entries
        ],
        "parsing_warnings": parsing_warnings,
    }

    # 6. Serialize report to disk (PCAP Module 4: json.dump)
    with open(output_file, mode="w", encoding="utf-8") as out_file:
        json.dump(report, out_file, indent=4)

    print(f"📊 Audit report saved to: {output_file}")
