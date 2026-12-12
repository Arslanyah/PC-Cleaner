
import shutil
import os


def get_disk_info():
    """Получение информации о диске C:"""

    drive = "C:\\"

    try:
        total, used, free = shutil.disk_usage(drive)

        return {
            "drive": "C:",
            "total": round(total / (1024 ** 3), 2),
            "used": round(used / (1024 ** 3), 2),
            "free": round(free / (1024 ** 3), 2),
            "used_percent": round((used / total) * 100, 1)
        }

    except Exception as error:
        return {
            "error": str(error)
        }
