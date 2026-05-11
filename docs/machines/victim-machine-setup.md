# Victim Machine Setup

The victim machine is the safe target application.

Container name:

```text
foundations-victim-app
```

## Defined In

```text
vulnerable-app/Dockerfile
vulnerable-app/package.json
vulnerable-app/src/server.js
```

## Endpoints

```text
GET /
GET /health
GET /login
```

Any other path returns `404 Not Found`.

## Log Location

Inside the victim container:

```text
/app/logs/access.log
```

On the host:

```text
vulnerable-app/logs/access.log
```

## Enter Victim Machine

```bash
docker exec -it foundations-victim-app sh
```
