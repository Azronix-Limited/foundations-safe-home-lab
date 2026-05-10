# Lab Network Setup

## Network Name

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

## Why the Network Matters

The containers can talk to each other by service name.

For example, the attacker can reach the victim using:

```text
http://victim-app:3000
```

The learner does not need to know the victim's IP address.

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

## Confirm Network Connectivity

From inside the attacker machine:

```bash
ping victim-app
nc -vz victim-app 3000
curl http://victim-app:3000
```

## Why This Is Safer Than Testing Random Targets

The network is private to the lab.

The victim is intentionally created.

The logs are available.

The environment can be deleted and rebuilt.
