import tkinter as tk
from tkinter import ttk, messagebox, filedialog

root = tk.Tk()
root.title("Гунькин Артём Владиславович")
root.geometry("600x400")

menu_bar = tk.Menu(root)
root.config(menu=menu_bar)

text_data = tk.StringVar()

def load_text():
    file_path = filedialog.askopenfilename(title="Выберите текстовый файл", filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")])
    if file_path:
        with open(file_path, "r", encoding="utf-8") as f:
            text_data.set(f.read())
            text_box.delete("1.0", tk.END)
            text_box.insert("1.0", text_data.get())

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Загрузить текст", command=load_text)
menu_bar.add_cascade(label="Файл", menu=file_menu)

notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both", padx=10, pady=10)

tab1 = ttk.Frame(notebook)
notebook.add(tab1, text="Калькулятор")

num1 = tk.Entry(tab1, width=10)
num2 = tk.Entry(tab1, width=10)
num1.grid(row=0, column=0, padx=10, pady=20)
num2.grid(row=0, column=2, padx=10, pady=20)

operation = ttk.Combobox(tab1, values=["+", "-", "*", "/"], width=3)
operation.current(0)
operation.grid(row=0, column=1)

result_label = tk.Label(tab1, text="Результат: ")
result_label.grid(row=1, column=0, columnspan=3)

def calculate():
    try:
        a = float(num1.get())
        b = float(num2.get())
        op = operation.get()
        if op == "+":
            res = a + b
        elif op == "-":
            res = a - b
        elif op == "*":
            res = a * b
        elif op == "/":
            res = a / b
        result_label.config(text=f"Результат: {res}")
    except:
        messagebox.showerror("Ошибка", "Введите корректные числа")

btn_calc = tk.Button(tab1, text="Вычислить", command=calculate)
btn_calc.grid(row=2, column=0, columnspan=3, pady=10)

tab2 = ttk.Frame(notebook)
notebook.add(tab2, text="Выбор")

var1 = tk.BooleanVar()
var2 = tk.BooleanVar()
var3 = tk.BooleanVar()

cb1 = tk.Checkbutton(tab2, text="Первый", variable=var1)
cb2 = tk.Checkbutton(tab2, text="Второй", variable=var2)
cb3 = tk.Checkbutton(tab2, text="Третий", variable=var3)

cb1.pack(pady=10)
cb2.pack(pady=10)
cb3.pack(pady=10)

def show_choice():
    selected = []
    if var1.get():
        selected.append("первый")
    if var2.get():
        selected.append("второй")
    if var3.get():
        selected.append("третий")
    if len(selected) == 0:
        messagebox.showwarning("Выбор", "Ничего не выбрано")
    elif len(selected) == 3:
        messagebox.showinfo("Выбор", "Вы выбрали все варианты")
    else:
        messagebox.showinfo("Выбор", "Вы выбрали: " + ", ".join(selected))

btn_choice = tk.Button(tab2, text="Показать выбор", command=show_choice)
btn_choice.pack(pady=20)

tab3 = ttk.Frame(notebook)
notebook.add(tab3, text="Текст")

text_box = tk.Text(tab3, wrap="word")
text_box.pack(expand=True, fill="both", padx=10, pady=10)

root.mainloop()
