#!/bin/bash
set -euo pipefail

DIR=${1:?Usage: cleanup.sh <directory> [days]}
DAYS=${2:-7}

echo "Log files older than $DAYS days in $DIR:"
find "$DIR" -type f -name "*.log" -mtime +"$DAYS"

read -p "Delete these files? (y/N) " answer
if [ "$answer" = "y" ]; then
    find "$DIR" -type f -name "*.log" -mtime +"$DAYS" -delete
    echo "Deleted."
else
    echo "Nothing deleted."
fi

