import shutil
import ctypes


def get_disk_info():
    """Получение информации о системных дисках Windows."""

    disks = []

    bitmask = ctypes.windll.kernel32.GetLogicalDrives()

    for letter in range(26):
        if bitmask & (1 << letter):
            drive = f"{chr(65 + letter)}:\\"

            try:
                total, used, free = shutil.disk_usage(drive)

                disks.append({
                    "name": drive,
                    "total": round(total / (1024 ** 3), 2),
                    "used": round(used / (1024 ** 3), 2),
                    "free": round(free / (1024 ** 3), 2),
                    "percent": round((used / total) * 100, 1)
                })

            except OSError:
                continue

    return disks