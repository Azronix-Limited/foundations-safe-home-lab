# Tool Workflow: ffuf Basics

Create a small wordlist:

```bash
printf "admin\nbackup\nconfig\n.env\ndebug\nserver-status\nphpinfo\nlogin\n" > /tmp/common.txt
```

Run ffuf:

```bash
ffuf -u http://victim-app:3000/FUZZ -w /tmp/common.txt
```
