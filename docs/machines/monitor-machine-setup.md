# Monitor Machine Setup

The monitor machine watches the victim machine logs.

Container name:

```text
foundations-monitor
```

## Defined In

```text
docker/monitor/Dockerfile
docker/monitor/monitor.py
```

## Enter Monitor Machine

```bash
docker exec -it foundations-monitor sh
```

Then:

```bash
cat /logs/access.log
```
