
import webview
import os

from backend.system_info import get_disk_info
from backend.cleaner import scan_temp_files


# Python API для Frontend
class Api:

    def get_disk_info(self):
        return get_disk_info()

    def scan_junk(self):
        return scan_temp_files()


# Пути проекта
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(BASE_DIR, "frontend", "index.html")


# Создание API
api = Api()


# Создание окна приложения
window = webview.create_window(
    title="PC Cleaner",
    url=HTML_PATH,
    width=1200,
    height=750,
    min_size=(900, 600),
    resizable=True,
    background_color="#101412",
    js_api=api
)


# Запуск приложения
if __name__ == "__main__":
    webview.start(debug=False)
