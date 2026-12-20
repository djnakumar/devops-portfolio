#!/bin/bash
set -euo pipefail

URL=${1:-https://example.com}
code=$(curl -s -o /dev/null -w '%{http_code}' --max-time 10 "$URL" || true)

if [ "$code" = "200" ]; then
    echo "OK: $URL returned $code"
    exit 0
else
    echo "FAIL: $URL returned $code"
    exit 1
fi
