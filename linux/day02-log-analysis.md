<!-- usage of GREP cmd in linux -->


<!-- This cmd is direct & simple way of finding the word you are filtering out  -->
grep ERROR app.log 

<!-- This coomand with the help of -c we can get the no of matches for the word we are searching in file. -->
grep -c ERROR app.log

<!-- this cmd helps to search case sensitive words either in caps or small -->
grep -i warning app.log

<!-- sed cmd used for replace a word with respect to our input, this willl replace all the words in the file -->
sed 's/ERROR/ERR/g' app.log

<!-- with the help of this cmd we can filter the specific word which are in sequence & display it -->
awk '{print $1}' app.log

<!-- first sort will display the output in alpabetic order, second uniq -c displays number of words repeated, 3rd sort -n displays in ascending order & lastly r is reverse order. -->
awk '{print $1}' app.log | sort | uniq -c | sort -nr

<!-- can use sort -u for ignoring duplicates -->

sort -u


<!-- random log file creation cmd -->

for i in $(seq 1 500); do echo "10.0.0.$((RANDOM%10)) - - [06/Dec/2026] GET /api/$((RANDOM%5)) $([ $((RANDOM%4)) -eq 0 ] && echo 500 || echo 200)"; done > access.log


------------------------------------------------------------------------------------

$ awk '{print $1}' access.log | sort -nr | uniq -c |head -5
     39 10.0.0.9
     57 10.0.0.8
     51 10.0.0.7
     54 10.0.0.6
     55 10.0.0.5


$ grep -c "500$" access.log
135

$ awk '{print $6}' access.log | sort -u
/api/0
/api/1
/api/2
/api/3
/api/4

$ wc -l access.log
500 access.log

top ten ips cmd

awk '{print $1}' access.log | sort | uniq -c | sort -nr | head -10

this is for appending data from stderr to std out but it should be from out.log to 2>&1
out.log 2>&1