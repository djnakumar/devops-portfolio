##script to check disk usage & alert

import shutil

THRESHOLD = 80

def check_disk(path, threshold):
    total, used, free = shutil.disk_usage(path)
    pct = used / total * 100
    free_gb = free / (1024 ** 3)
    status = "ALERT" if pct > threshold else "OK"
    return status, pct, free_gb

status, pct, free_gb = check_disk("C:\\", THRESHOLD)
print(f"{status}: {pct:.1f}% used, {free_gb:.1f} GB free")

status, pct, free_gb = check_disk("C:\\", 5)
print(f"{status}: {pct:.1f}% used, {free_gb:.1f} GB free")

#output
#$ py disk_check.py
#OK: 33.2% used, 316.7 GB free
#ALERT: 33.2% used, 316.7 GB free


##sample script to Run

#import shutil

#total, used, free = shutil.disk_usage("C:\\")
#pct = used / total * 100
#print(f"Disk used: {pct:.1f}%")
#
#if pct > 80:
#    print("ALERT")
#else:
#    print("OK")

#output
#$ py disk_check.py
#Disk used: 33.4%
#OK

#import shutil brings in a built-in module that can read disk information.
#shutil.disk_usage(...) returns three numbers (in bytes). Python unpacks them into total, used and free.
#used / total * 100 turns them into a percentage.
#{pct:.1f} prints it with one decimal place.
#if pct > 80 is the same decision your shell script made, written in Python.