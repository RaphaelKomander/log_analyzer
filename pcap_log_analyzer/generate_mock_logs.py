import os
import random
from datetime import datetime, timedelta


def create_mock_logs(output_dir: str = "raw_logs") -> None:
    """Generates sample .log files with valid entries and intentional anomalies."""
    os.makedirs(output_dir, exist_ok=True)

    # Seed random for reproducible test runs (PCAP Module 1: random module)
    random.seed(42)

    base_time = datetime(2026, 11, 13, 8, 0, 0)

    log_templates = {
        "server_01.log": [
            ("INFO", "Service worker initialized successfully"),
            ("INFO", "Database connection pool established (size=10)"),
            ("WARNING", "High memory usage detected at 82%"),
            ("ERROR", "504 | Gateway timeout while reaching upstream payment API"),
            ("INFO", "Scheduled cache cleanup completed"),
            ("ERROR", "500 | Unhandled NullPointerException in order_processor"),
            ("INFO", "Health check ping OK"),
        ],
        "auth_service.log": [
            ("INFO", "User 'admin' session token refreshed"),
            ("SECURITY", "192.168.1.45 | Failed login attempt (invalid password)"),
            ("INFO", "OAuth2 handshake completed for client_id=9821"),
            ("SECURITY", "10.0.0.88 | Multiple failed SSH attempts detected"),
            ("WARNING", "Deprecated TLS 1.1 cipher suite requested"),
            ("ERROR", "401 | JWT signature verification failed"),
            ("SECURITY", "203.0.113.19 | Suspicious privilege escalation blocked"),
        ],
    }

    # Intentional malformed lines to trigger custom PCAP exceptions
    corrupted_lines = [
        "2026-13-45 99:00:00 | ERROR | Invalid calendar date for CorruptedTimestampError\n",
        "MALFORMED_LINE_WITHOUT_PIPE_DELIMITERS\n",
        "2026-11-13 08:15:22 | UNKNOWN_LEVEL | Missing expected payload structure\n",
    ]

    for filename, entries in log_templates.items():
        filepath = os.path.join(output_dir, filename)
        current_time = base_time

        with open(filepath, mode="w", encoding="utf-8") as file:
            for index, (level, message) in enumerate(entries):
                # Advance timestamp by a random number of seconds
                current_time += timedelta(seconds=random.randint(15, 180))
                timestamp_str = current_time.strftime("%Y-%m-%d %H:%M:%S")
                file.write(f"{timestamp_str} | {level} | {message}\n")

                # Inject a corrupted line midway through each file
                if index == 3:
                    bad_line = random.choice(corrupted_lines)
                    file.write(bad_line)

        print(f"✅ Created {filepath}")


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    target_dir = os.path.join(base_dir, "raw_logs")
    create_mock_logs(target_dir)
