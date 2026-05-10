# Victim Machine Setup

## What the Victim Machine Is

The victim machine is the safe target application.

In this lab, it is a Node.js Express web application running in a Docker container called:

```text
week01-victim-app
```

It receives requests from the attacker machine and writes logs for the monitor machine.

## Where It Is Defined

```text
vulnerable-app/Dockerfile
vulnerable-app/package.json
vulnerable-app/src/server.js
```

## What Gets Installed

The victim machine uses:

```text
node:20-alpine
express
```

## Why Node.js Express Is Used

Express is small, simple, and easy to understand.

For Week 1, the goal is not to exploit a complex vulnerability. The goal is to understand lab isolation, request flow, and logging.

## Victim Endpoints

### Home Endpoint

```text
GET /
```

Used to confirm the victim app is running.

### Health Endpoint

```text
GET /health
```

Used to check service health.

### Login Placeholder

```text
GET /login
```

Used as a simple realistic web path.

### Unknown Paths

Any other path returns:

```text
404 Not Found
```

Examples:

```text
/admin
/.env
/backup
/config
/debug
```

These are useful because attackers often check these paths during reconnaissance.

## Log File Location

Inside the victim container:

```text
/app/logs/access.log
```

On the host machine:

```text
vulnerable-app/logs/access.log
```

This works because Docker Compose mounts the host folder into the victim container:

```yaml
volumes:
  - ./vulnerable-app/logs:/app/logs
```

## Example Log Entry

```json
{
  "timestamp": "2026-04-25T10:01:05.000Z",
  "level": "WARN",
  "machine_role": "victim",
  "source_ip": "::ffff:172.20.0.3",
  "method": "GET",
  "path": "/.env",
  "status": 404,
  "user_agent": "curl/8.0"
}
```

## Why the Victim Logs Matter

The logs show what the attacker did.

A security analyst can use these logs to answer:

```text
Who made the request?
What path was requested?
Was it successful?
Was it suspicious?
Was the activity manual or automated?
```

## How to View Victim Logs

From the host machine:

```bash
cat vulnerable-app/logs/access.log
```

Or live:

```bash
tail -f vulnerable-app/logs/access.log
```

## How to Open a Shell Inside the Victim Machine

```bash
docker exec -it week01-victim-app sh
```

Inside the victim machine, inspect logs:

```bash
cat /app/logs/access.log
```

## What Makes This a Victim Machine

It is the target of testing.

It is safe because:

```text
it is local
it is disposable
it has no real user data
it is isolated from production systems
it can be deleted and rebuilt
```
