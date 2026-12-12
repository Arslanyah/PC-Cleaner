import os
import tempfile


def scan_temp_files():
    """Сканирование временных файлов без удаления."""

    temp_paths = [
        tempfile.gettempdir(),
        r"C:\Windows\Temp"
    ]

    total_size = 0
    total_files = 0
    errors = []

    for folder in temp_paths:
        if not os.path.isdir(folder):
            continue

        for root, dirs, files in os.walk(folder):
            for filename in files:
                file_path = os.path.join(root, filename)

                try:
                    file_size = os.path.getsize(file_path)
                    total_size += file_size
                    total_files += 1

                except (PermissionError, OSError):
                    errors.append(file_path)

    return {
        "files_found": total_files,
        "size_bytes": total_size,
        "size_mb": round(total_size / (1024 ** 2), 2),
        "errors_count": len(errors)
    }