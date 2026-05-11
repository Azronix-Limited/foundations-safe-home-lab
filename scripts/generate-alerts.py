import json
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

ALERT_THRESHOLD = 3

if not LOG_FILE.exists():
    print("No logs found.")
    raise SystemExit

events = []

for line in LOG_FILE.read_text(errors="ignore").splitlines():
    try:
        events.append(json.loads(line))
    except json.JSONDecodeError:
        continue

matches = [
    event for event in events
    if event.get("path") in SUSPICIOUS_PATHS
]

if len(matches) >= ALERT_THRESHOLD:
    print("ALERT: Possible reconnaissance activity detected.")
    print(f"Suspicious path requests: {len(matches)}")
    print(f"Alert threshold: {ALERT_THRESHOLD}")
else:
    print("No alert threshold reached.")
    print(f"Suspicious path requests: {len(matches)}")
    print(f"Alert threshold: {ALERT_THRESHOLD}")
