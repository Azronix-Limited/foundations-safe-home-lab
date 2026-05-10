import time
from pathlib import Path

LOG_FILE = Path("/logs/access.log")

print("Monitor started. Watching victim logs...")

seen = 0

while True:
    if LOG_FILE.exists():
        lines = LOG_FILE.read_text(errors="ignore").splitlines()
        new_lines = lines[seen:]

        for line in new_lines:
            print(f"[MONITOR] {line}")

        seen = len(lines)

    time.sleep(2)
