# Manual Workflow: curl Basics

Run these from inside the attacker machine.

```bash
curl http://victim-app:3000
curl -I http://victim-app:3000
curl http://victim-app:3000/admin
curl http://victim-app:3000/.env
```

`curl` sends HTTP requests from the terminal.

Each request is logged by the victim machine.
