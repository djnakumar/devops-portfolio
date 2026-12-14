<!-- Next to each line, write what a bad result looks like (for example, load average much higher than your CPU count) -->

How to check high CPU utilization, process identification, OOM issues

im creating a dummy process & make it as an example of on how to procced with handling the above issues.

exmp:

root@ubuntu:~$ yes > /dev/null &
[1] 24970  ---pid

root@ubuntu:~$ jobs
[1]+  Running                 yes > /dev/null &

root@ubuntu:~$ ps -ef | grep yes
root       24970    4381 95 18:18 pts/1    00:01:28 yes
root       27365    4381  0 18:20 pts/1    00:00:00 grep --color=auto yes




root@ubuntu:~$ top
top - 18:20:56 up 51 min,  0 user,  load average: 1.08, 0.43, 0.16
Tasks: 134 total,   2 running, 132 sleeping,   0 stopped,   0 zombie
%Cpu(s): 57.5 us, 41.9 sy,  0.0 ni,  0.0 id,  0.0 wa,  0.0 hi,  0.0 si,  0.7 st 
MiB Mem :   1903.2 total,   1032.2 free,    451.9 used,    584.8 buff/cache     
MiB Swap:   1024.0 total,   1024.0 free,      0.0 used.   1451.3 avail Mem 

    PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM     TIME+ COMMAND                                    
  24970 root      20   0    2700   1564   1460 R  97.0   0.1   2:02.74 yes                                        
   1310 root      39  19 1243452  54788  40380 S   0.3   2.8   0:07.75 node                                       
      1 root      20   0   21976  13284   9568 S   0.0   0.7   0:03.07 systemd                                    
      2 root      20   0       0      0      0 S   0.0   0.0   0:00.00 kthreadd                                   
      3 root      20   0       0      0      0 S   0.0   0.0   0:00.00 pool_work




root@ubuntu:~$ kill -15 24970


root@ubuntu:~$ ps -ef | grep yes
root       30484    4381  0 18:22 pts/1    00:00:00 grep --color=auto yes
[1]+  Terminated              yes > /dev/null

kill -9 PID -- optional

root@ubuntu:~$ uptime              
 18:23:43 up 54 min,  0 user,  load average: 0.31, 0.49, 0.24


root@ubuntu:~$ free -m 
               total        used        free      shared  buff/cache   available
Mem:            1903         450        1033           1         584        1452
Swap:           1023           0        1023

root@ubuntu:~$ df -h ---# disk space per mount
Filesystem      Size  Used Avail Use% Mounted on
tmpfs           191M  992K  190M   1% /run
/dev/vda1        19G  5.5G   13G  30% /
tmpfs           952M   84K  952M   1% /dev/shm
tmpfs           5.0M     0  5.0M   0% /run/lock
/dev/vda16      881M  117M  703M  15% /boot
/dev/vda15      105M  6.2M   99M   6% /boot/efi



root@ubuntu:~$ df -i --inodes (can be full even if space is free)
Filesystem      Inodes  IUsed   IFree IUse% Mounted on
tmpfs           243611    689  242922    1% /run
/dev/vda1      2490368 163187 2327181    7% /
tmpfs           243611      2  243609    1% /dev/shm
tmpfs           243611      4  243607    1% /run/lock
/dev/vda16       58496    604   57892    2% /boot
/dev/vda15           0      0       0     - /boot/efi


root@ubuntu:~$ du -sh ~/* 2>/dev/null --- which folders are big
0       /root/filesystem




root@ubuntu:~$ vmstat 1 5   ----CPU, memory, IO over 5 seconds
procs -----------memory---------- ---swap-- -----io---- -system-- -------cpu-------
 r  b   swpd   free   buff  cache   si   so    bi    bo   in   cs us sy id wa st gu
 2  0      0 1056088  44524 555076    0    0   153    22  265    3  5  5 90  0  0  0
 0  0      0 1056088  44524 555116    0    0     0     0  260  528  2  5 93  0  0  0
 0  0      0 1056088  44524 555116    0    0     0     0  268  522  2  5 93  0  0  0
 0  0      0 1056088  44524 555116    0    0     0     0  252  497  1  3 96  0  0  0
 0  0      0 1055836  44524 555116    0    0     0     0  251  462  3  3 94  0  0  0




root@ubuntu:~$ ss -tulpn  --listening ports
Netid    State     Recv-Q    Send-Q                              Local Address:Port          Peer Address:Port    Process                                                                                                           
udp      UNCONN    0         0                                      127.0.0.54:53                 0.0.0.0:*        users:(("systemd-resolve",pid=1211,fd=16))                                                                       
udp      UNCONN    0         0                                   127.0.0.53%lo:53                 0.0.0.0:*        users:(("systemd-resolve",pid=1211,fd=14))                                                                       
udp      UNCONN    0         0                                      172.30.1.2:68                 0.0.0.0:*        users:(("dhcpcd",pid=1158,fd=7))                                                                                 




root@ubuntu:~$ curl -I https://google.com 
HTTP/2 301 
location: https://www.google.com/
content-type: text/html; charset=UTF-8
content-security-policy-report-only: object-src 'none';base-uri 'self';script-src 'nonce-cNwmHkDsKz98WTil7cGKhA' 'strict-dynamic' 'report-sample' 'unsafe-eval' 'unsafe-inline' https: http:;report-uri https://csp.withgoogle.com/csp/gws/other-hp
date: Sun, 13 Dec 2026 18:28:22 GMT
expires: Tue, 12 Jan 2027 18:28:22 GMT
cache-control: public, max-age=2592000
server: gws
content-length: 220
x-xss-protection: 0
x-frame-options: SAMEORIGIN
alt-svc: h3=":443"; ma=2592000,h3-29=":443"; ma=2592000






The server is slow: what do you check first, and in what order?

Slow server order. A better order is:

uptime ---(load average)
top ---(CPU, and the wa value for IO wait)
free -m ---(memory, which you didn't mention)
df -h and df -i ---(disk space and inodes)
vmstat 1 5 ---(CPU, memory and IO together)
ss -tulpn ---(network and ports), then logs with tail -f

du isn't a first check. It only helps after df shows which disk is full. ps -ef is useful, but top already shows the busiest processes.


du vs df. Right idea. To be complete: a deleted file stays on disk while a process still has it open. Find it with lsof | grep deleted, then restart that process to free the space. Also check df -i, because a disk can be "full" from running out of inodes.


practical rule: try kill -15 first, and use -9 only if the process won't exit, because -9 skips cleanup.