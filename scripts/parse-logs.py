import json
from collections import Counter
from pathlib import Path

LOG_FILE = Path("vulnerable-app/logs/access.log")

SUSPICIOUS_PATHS = {
    "/admin",
    "/backup",
    "/config",
    "/.env",
    "/debug",
    "/server-status",
    "/phpinfo",
}

if not LOG_FILE.exists():
    print("No log file found yet.")
    exit()

events = []

for line in LOG_FILE.read_text(errors="ignore").splitlines():
    try:
        events.append(json.loads(line))
    except json.JSONDecodeError:
        continue

path_counter = Counter(event["path"] for event in events)
status_counter = Counter(event["status"] for event in events)
suspicious_events = [
    event for event in events
    if event.get("path") in SUSPICIOUS_PATHS
]

print("\n=== Lab Log Summary ===")
print(f"Total events: {len(events)}")
print(f"Suspicious path events: {len(suspicious_events)}")

print("\n=== Status Codes ===")
for status, count in status_counter.most_common():
    print(f"{status}: {count}")

print("\n=== Top Requested Paths ===")
for path, count in path_counter.most_common():
    print(f"{path}: {count}")

print("\n=== Suspicious Events ===")
for event in suspicious_events:
    print(
        f"{event['timestamp']} | {event['method']} {event['path']} | "
        f"status={event['status']} | source={event['source_ip']} | user_agent={event['user_agent']}"
    )
