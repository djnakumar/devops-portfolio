#!/bin/bash
set -euo pipefail

THRESHOLD=${1:-80}
usage=$(df / | awk 'NR==2 {print $5}' | tr -d '%')

if [ "$usage" -ge "$THRESHOLD" ]; then
    echo "ALERT : disk usage is ${usage}% (threshold ${THRESHOLD}%)"
    exit 1
else
    echo "OK: disk usage is ${usage}%"
fi
