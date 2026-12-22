shell scripting nortes for few example scenarios

Script 1: disk_alert.sh (disk usage alert)

creating a Bash health‑check that alerts when root‑filesystem disk usage exceeds a threshold limit

#!/bin/bash
set -euo pipefail

THRESHOLD=${1:-80}
usage=$(df / | awk 'NR==2 {print $5}' | tr -d '%')

if [ "$usage" -ge "$THRESHOLD" ]; then
    echo "ALERT: disk usage is ${usage}% (threshold ${THRESHOLD}%)"
    exit 1
else
    echo "OK: disk usage is ${usage}%"
fi

chmod +x disk_alert.sh
./disk_alert.sh
./disk_alert.sh 5 --> here 5 denotes the limit we are mentioning for the threshold manually.
echo $? --> gives last run command exit code.

Script 2: cleanup.sh (delete old log files, with a safety check)

Created an test dir/files for an throwaway, so that no other existing logs with real data will be impacted.

mkdir -p /tmp/logs
touch -d "10 days ago" /tmp/logs/old.log
touch /tmp/logs/new.log
./cleanup.sh /tmp/logs 7 --> here 7 denotes for last 7 days

what the script does
for monitoring purpose mostly

Reads disk usage
Compares it to a threshold
Prints ALERT or OK
Exits with a meaningful status code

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

why we are using 
        set -euo pipefail
-- for strict error handling, This makes your script safer and easier to debug
-e → exit if any command fails
-u → exit if you use an undefined variable
-o pipefail → if a pipeline fails, the whole pipeline fails


Script 3: health_check.sh (is a website up?)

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


Testing it with a good and a bad address to undrstand what it prints 
./health_check.sh
./health_check.sh https://example.com/does-not-exist


final setup is with crontab
crontab -e
cron tab runs this scrit for every 5 min.

*/5 * * * * /home/YOU/scripts/health_check.sh >> /tmp/health.log 2>&1
The five fields are minute, hour, day of month, month, day of week. The >> ... 2>&1

---------------------------------------------------------------
corrections:
set -e: the idea is right, but it's about the script, not a pipeline. It makes the script exit immediately when any command fails (returns a non-zero code).
set -u: -u treats an unset variable as an error and stops. For example, echo $NAME with NAME never set would exit instead of printing a blank. It catches typos in variable names.
pipefail: Normally a pipeline's result is just the last command's result, so false | true counts as success. With pipefail, the pipeline fails if any command in it fails. It's the third piece of set -euo pipefail, and it works on its own too.
Arguments: you pass them after the script name, like ./disk_alert.sh 80. Inside the script, $1 is the first argument, $2 the second, and $@ is all of them. ${1:-80} means "use the first argument, or 80 if none was given". That's how the threshold became changeable.
Cron: the command is crontab -l to list jobs, and crontab -e to edit them (not -m). The schedule has five fields: minute, hour, day of month, month, day of week. For example */5 * * * * runs every 5 minutes.
Exit code 0: correct. Add that any other number means failure, echo $? shows the last command's code, and CI tools such as GitLab fail a job on a non-zero code.