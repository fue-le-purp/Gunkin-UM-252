import tkinter as tk
from tkinter import messagebox
import requests
import json

def fetch_repo_info():
    repo_name = entry.get().strip()
    if not repo_name:
        messagebox.showwarning("Ошибка", "Введите имя репозитория")
        return

    url = f"https://api.github.com/repos/{repo_name}"
    try:
        response = requests.get(url)
        data = response.json()

        if "owner" not in data:
            messagebox.showerror("Ошибка", "Репозиторий не найден")
            return

        owner = data["owner"]
        result = {
            "company": None,
            "created_at": data.get("created_at"),
            "email": None,
            "id": owner.get("id"),
            "name": owner.get("login"),
            "url": owner.get("url")
        }

        with open("result.json", "w", encoding="utf-8") as f:
            json.dump(result, f, indent=4, ensure_ascii=False)

        messagebox.showinfo("Успех", "Информация сохранена в result.json")

    except Exception as e:
        messagebox.showerror("Ошибка", f"Произошла ошибка: {e}")

root = tk.Tk()
root.title("Гунькин Артём Владиславович")
root.geometry("400x150")

label = tk.Label(root, text="Введите имя репозитория:")
label.pack(pady=10)

entry = tk.Entry(root, width=30)
entry.pack()

btn = tk.Button(root, text="Получить JSON", command=fetch_repo_info)
btn.pack(pady=10)

root.mainloop()
