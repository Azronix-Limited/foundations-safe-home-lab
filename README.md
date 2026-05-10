# Week 1: Building a Safe Home Cybersecurity Lab

This lab creates a safe isolated cybersecurity environment with three machines:

1. **Attacker machine**: Kali-based container used to run testing tools.
2. **Victim machine**: Node.js web application that receives requests and writes logs.
3. **Monitor machine**: Python-based log watcher that observes victim activity.

## Start the Lab

```bash
docker compose up --build
```

Open a second terminal and enter the attacker machine:

```bash
docker exec -it week01-attacker bash
```

From inside the attacker machine:

```bash
curl http://victim-app:3000
./scripts/simulate-attack.sh
```

From your host machine, parse the victim logs:

```bash
python3 scripts/parse-logs.py
```

## Machine Setup Documentation

Read these files:

```text
docs/machines/attacker-machine-setup.md
docs/machines/victim-machine-setup.md
docs/machines/monitor-machine-setup.md
docs/machines/network-setup.md
```
