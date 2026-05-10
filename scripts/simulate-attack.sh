#!/bin/bash

TARGET="http://victim-app:3000"

echo "[*] Attacker machine: sending normal request..."
curl -s "$TARGET/" > /dev/null

echo "[*] Attacker machine: sending health check..."
curl -s "$TARGET/health" > /dev/null

echo "[*] Attacker machine: sending suspicious path discovery requests..."

for path in admin backup config .env debug server-status phpinfo; do
  echo "Testing /$path"
  curl -s -o /dev/null -w "%{http_code} $TARGET/$path\n" "$TARGET/$path"
  sleep 1
done

echo "[*] Simulation complete. Check victim logs from the host:"
echo "cat vulnerable-app/logs/access.log"
