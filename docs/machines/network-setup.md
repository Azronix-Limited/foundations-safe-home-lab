# Lab Network Setup

Docker Compose creates a private bridge network:

```text
cyber-lab-network
```

## Machines on the Network

```text
attacker
victim-app
monitor
```

## Request Flow

```text
Attacker Machine
  |
  | curl http://victim-app:3000/admin
  v
Victim Machine
  |
  | writes access.log
  v
Monitor Machine
  |
  | displays log line
  v
Learner sees evidence
```
