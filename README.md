# Foundations: Safe Home Cybersecurity Lab

A beginner-friendly cybersecurity lab for building isolated attacker, victim, and monitoring environments using Docker and GitHub Codespaces.

This lab teaches the foundation of safe cybersecurity practice: do not test against systems you do not own or control. Instead, build a controlled environment where testing, logging, detection, and investigation can happen safely.

## Lab Architecture

```text
GitHub Codespace or Local Machine
│
└── Docker Compose Lab Network
    ├── attacker
    ├── victim-app
    └── monitor
```

## Quick Start

Start the lab:

```bash
docker compose up --build
```

Open another terminal and enter the attacker machine:

```bash
docker exec -it foundations-attacker bash
```

Inside the attacker machine:

```bash
curl http://victim-app:3000
./scripts/simulate-attack.sh
```

Exit the attacker machine:

```bash
exit
```

Parse the logs:

```bash
python3 scripts/parse-logs.py
```

Generate an alert:

```bash
python3 scripts/generate-alerts.py
```

Expected alert:

```text
ALERT: Possible reconnaissance activity detected.
```

## Codespaces Explanation

Codespaces gives the learner one cloud development machine. Docker Compose then creates multiple lab machines as containers inside it.

```text
Codespaces is the cloud computer.
Docker Compose creates the lab machines inside it.
You work from the attacker machine.
The victim machine receives your requests.
The monitor machine watches the logs.
```

## Machine Setup Documentation

Read:

```text
docs/machines/attacker-machine-setup.md
docs/machines/victim-machine-setup.md
docs/machines/monitor-machine-setup.md
docs/machines/network-setup.md
```

## Safety Notice

Only test the systems inside this lab. Do not run scanning or attack tools against public websites, school systems, company systems, or random IP addresses.
