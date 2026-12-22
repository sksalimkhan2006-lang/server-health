import shutil

total, used, free = shutil.disk_usage("/")
disk = used / total * 100

mem = {}
with open("/proc/meminfo") as f:
    for line in f:
        name, value = line.split(":")
        mem[name] = int(value.split()[0])

ram = (mem["MemTotal"] - mem["MemAvailable"]) / mem["MemTotal"] * 100

for item, percent in [("Disk", disk), ("RAM", ram)]:
    status = "WARNING" if percent > 80 else "OK"
    print(f"{item} used: {percent:.1f}% - {status}")
