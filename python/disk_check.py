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