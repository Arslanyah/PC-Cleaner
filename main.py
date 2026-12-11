
import customtkinter as ctk

# Настройки
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Главное окно
app = ctk.CTk()
app.title("PC Cleaner")
app.geometry("900x600")
app.resizable(False, False)

# Боковое меню
sidebar = ctk.CTkFrame(app, width=200, corner_radius=0)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# Название
logo = ctk.CTkLabel(
    sidebar,
    text="PC CLEANER",
    font=("Arial", 23, "bold")
)
logo.pack(pady=30)

# Кнопки меню
dashboard_btn = ctk.CTkButton(
    sidebar, text="Dashboard", width=170
)
dashboard_btn.pack(pady=10)

cleaner_btn = ctk.CTkButton(
    sidebar, text="Junk Cleaner", width=170
)
cleaner_btn.pack(pady=10)

disk_btn = ctk.CTkButton(
    sidebar, text="Disk Space", width=170
)
disk_btn.pack(pady=10)

settings_btn = ctk.CTkButton(
    sidebar, text="Settings", width=170
)
settings_btn.pack(pady=10)

# Основная область
main_frame = ctk.CTkFrame(app, corner_radius=0)
main_frame.pack(side="right", fill="both", expand=True)

title = ctk.CTkLabel(
    main_frame,
    text="Welcome to PC Cleaner",
    font=("Arial", 28, "bold")
)
title.pack(pady=50)

description = ctk.CTkLabel(
    main_frame,
    text="Keep your PC clean and optimized.",
    font=("Arial", 16)
)
description.pack(pady=10)

app.mainloop()
