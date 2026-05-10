import json
from pathlib import Path

LOG_FILE = Path("vulnerable-app/logs/access.log")

sensitive_paths = {"/admin", "/backup", "/config", "/.env", "/debug"}

if not LOG_FILE.exists():
    print("No logs found.")
    raise SystemExit

events = []
for line in LOG_FILE.read_text(errors="ignore").splitlines():
    try:
        events.append(json.loads(line))
    except json.JSONDecodeError:
        pass

matches = [event for event in events if event.get("path") in sensitive_paths]

if len(matches) >= 3:
    print("ALERT: Possible reconnaissance activity detected.")
    print(f"Sensitive path requests: {len(matches)}")
else:
    print("No alert threshold reached.")
