import shutil

total, used, free = shutil.disk_usage("C:\\")
free_percent = free / total * 100

print(f"Free space: {free_percent:.1f}%")

if free_percent < 90:
    print("WARNING: Disk space is low")
else:
    print("Disk space is OK")