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

pwd; ls -ltr; cd; mkdir -p; cp; mv; rm; chmod 755/644; chown; umask; useradd; usermod -aG; id; cat; less; head; tail -f
standard practice is 644 for files and 755 for directories

umask (user file-creation mode mask) is a command and system setting that determines the default permissions assigned to newly created files and directories. Unlike chmod, which modifies permissions on existing items, umask acts as a filter that removes specific permissions at the moment a file or folder is created.

hard link - it helps to take backup of file in realtime, even if we lost tyhe original file the backup realtime file exits.
soft link or symbolic link - unlike hard link this can take backup of same file but the main difference is in hard link it only takes or works for regular files, while this soft link can be used for all the files. 

A hard link always points a filename to data on a storage device. 
Create a hard link: ln notes.txt notes_hard.txt

A soft link always points a filename to another filename, which then points to information on a storage device.
Create a soft link: ln -s /var/log/syslog latest_log

 an inode is a data structure that stores a file's metadata and physical disk location
 • What it stores. File size, owner/group IDs, access permissions, timestamps, link count, and pointers to the actual data blocks on the disk.
• What it does NOT store. The file's name or its actual text/binary content.
How to view it. Run ls -i to see the inode numbers of files in your current directory, or stat <filename> to view full inode details

• Add to one group: sudo usermod -aG groupname username
• Add to multiple groups: sudo usermod -aG group1,group2 username

