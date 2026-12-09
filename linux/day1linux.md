#exploring files in linux system

/etc #Editable Text Configuration 
User & Group Accounts:
 -- /etc/passwd lists local user accounts,
 -- /etc/group defines user groups
 -- /etc/shadow securely stores encrypted password hashes
 Networking & DNS
 -- /etc/hosts maps hostnames to IP addresses locally
 -- /etc/hostname sets the machine's network name
 -- /etc/resolv.conf configures DNS servers
 Storage & Mounting
 -- /etc/fstab (File System Table) tells Linux which disk partitions and drives to mount automatically at boot
Service Configurations
 -- /etc/ssh/sshd_config for remote SSH access
 -- /etc/nginx/ for web server rules
Privilege Escalation
 -- /etc/sudoers controls which users or groups are permitted to run commands with administrative (root) privileges.

/var — Variable Runtime Data
/var holds files whose size and contents are expected to grow, shrink, or update frequently while the system runs.
var file prevents runaway logs or caches from filling up critical system partitions
System & Application Logs (/var/log). Your primary stop for troubleshooting. Key files include 
-- /var/log/syslog (Debian/Ubuntu)
-- /var/log/messages (RHEL/Fedora) for general system events
-- /var/log/auth.log for login attempts
-- /var/log/nginx/service-specific folders
Persistent Application State (/var/lib)
 Stores databases and stateful data that must survive reboots—such as MySQL/PostgreSQL database files
-- /var/lib/postgresql/ - MySQL/PostgreSQL database files
-- /var/lib/docker/ - Docker images/containers 
Application Caches (/var/cache)
Holds temporary, regenerable data to speed up operations, 
-- such as downloaded .deb or .rpm installer packages in /var/cache/apt/archives/
Application Caches (/var/cache)
-- /var/cache/apt/archives/ - Holds temporary, regenerable data to speed up operations, such as downloaded .deb or .rpm installer packages
Queues & Spools (/var/spool)
-- /var/spool/cron/ Holds data waiting to be processed, including scheduled user cron jobs, outgoing mail queues, and print jobs.
Web Content (/var/www)
-- /var/www -  The default document root for web servers like Apache and Nginx to serve website files
