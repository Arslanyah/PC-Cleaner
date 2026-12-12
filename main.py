
import webview
import os

# Путь к Frontend
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(BASE_DIR, "frontend", "index.html")

# Создание окна приложения
window = webview.create_window(
    title="PC Cleaner",
    url=HTML_PATH,
    width=1200,
    height=750,
    min_size=(900, 600),
    resizable=True,
    background_color="#101412"
)

# Запуск приложения
if __name__ == "__main__":
    webview.start(debug=False)

