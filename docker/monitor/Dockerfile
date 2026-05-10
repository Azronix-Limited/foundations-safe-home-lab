FROM python:3.12-slim

# This container is the monitoring machine.
# It watches the victim machine's log file and prints new events.

WORKDIR /monitor

COPY monitor.py .

CMD ["python", "monitor.py"]
