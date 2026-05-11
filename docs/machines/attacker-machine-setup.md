# Attacker Machine Setup

The attacker machine is the learner's testing environment.

Container name:

```text
foundations-attacker
```

It only sends test traffic to the victim machine inside the private Docker network.

## Defined In

```text
docker/attacker/Dockerfile
```

## Enter the Attacker Machine

```bash
docker exec -it foundations-attacker bash
```

## Test the Victim

```bash
ping victim-app
curl http://victim-app:3000
```

## Run Manual Tests

```bash
curl http://victim-app:3000/
curl http://victim-app:3000/health
curl http://victim-app:3000/login
curl http://victim-app:3000/admin
curl http://victim-app:3000/.env
```

## Run Simulation

```bash
./scripts/simulate-attack.sh
```
