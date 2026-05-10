# Attacker Machine Setup

## What the Attacker Machine Is

The attacker machine is the learner's testing environment.

In this lab, it is a Kali Linux based Docker container called:

```text
week01-attacker
```

It does not attack real websites or real infrastructure. It only sends test traffic to the victim machine inside the private Docker network.

## Where It Is Defined

```text
docker/attacker/Dockerfile
```

## Tools Installed

The attacker machine installs:

```text
curl
netcat
nmap
dnsutils
ping
openssl
python3
ffuf
nano
vim
```

## Why These Tools Are Installed

### curl

Used to send web requests manually.

Example:

```bash
curl http://victim-app:3000
```

### netcat

Used to check whether a port is reachable.

Example:

```bash
nc -vz victim-app 3000
```

### nmap

Used to scan the victim machine for open services.

Example:

```bash
nmap victim-app
```

### ffuf

Used for simple path discovery.

Example:

```bash
ffuf -u http://victim-app:3000/FUZZ -w wordlists/common.txt
```

### openssl

Used for hashes and basic security-related command line exercises.

Example:

```bash
echo -n "hello lab" | openssl dgst -sha256
```

## How to Enter the Attacker Machine

After starting the lab:

```bash
docker compose up --build
```

Open another terminal and run:

```bash
docker exec -it week01-attacker bash
```

Your prompt will change because you are now inside the attacker container.

## Confirm the Attacker Can Reach the Victim

Inside the attacker machine, run:

```bash
ping victim-app
```

Then:

```bash
curl http://victim-app:3000
```

Expected result:

```json
{
  "lab": "Week 1 Safe Home Cybersecurity Lab",
  "role": "victim machine",
  "status": "running"
}
```

## Run Manual Tests

```bash
curl http://victim-app:3000/
curl http://victim-app:3000/health
curl http://victim-app:3000/login
curl http://victim-app:3000/admin
curl http://victim-app:3000/.env
```

The `/admin` and `/.env` requests should return `404`. That is useful because the victim logs still record the suspicious request.

## Run the Attack Simulation Script

Inside the attacker machine:

```bash
./scripts/simulate-attack.sh
```

This script sends normal and suspicious requests to the victim application.

## Important Safety Rule

Only test the victim machine in this lab.

Do not run these tools against public websites, school systems, company systems, or random IP addresses.
