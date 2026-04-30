import tkinter as tk
from tkinter import ttk
import tokenize
from io import BytesIO
from io import StringIO

def tokenize_input():
    code = input_box.get("1.0", tk.END)

    # ===== BYTESIO TOKENIZATION =====
    print("\n===== BYTESIO TOKENIZATION (tokenize.tokenize) =====")
    byte_code = code.encode("utf-8")

    tokens_bytes = tokenize.tokenize(BytesIO(byte_code).readline)

    for t in tokens_bytes:
        print(t)

    for row in table.get_children():
        table.delete(row)

    print("\n===== STRINGIO TOKENIZATION (generate_tokens) =====")

    tokens = tokenize.generate_tokens(StringIO(code).readline)

    for t in tokens:
        token_type = t.type
        token_name = tokenize.tok_name[token_type]
        token_symbol = t.string
        print(f"{token_type} | {token_name} | {token_symbol}")

        if token_name != "ENDMARKER":
            table.insert("", tk.END, values=(token_type, token_name, token_symbol))


window = tk.Tk()
window.title("Python Tokenizer")
window.geometry("850x520")

style = ttk.Style()
style.theme_use("default")

style.configure("Treeview", rowheight=28, font=("Arial", 10))
style.configure("Treeview.Heading", font=("Arial", 11, "bold"), anchor="center")

label = tk.Label(window, text="Enter Python Code:")
label.pack(pady=5)

input_box = tk.Text(window, height=10, width=90)
input_box.pack(pady=5)

button = tk.Button(window, text="Tokenize", command=tokenize_input)
button.pack(pady=5)

columns = ("Token Type", "Classification", "Symbol")

table = ttk.Treeview(window, columns=columns, show="headings")

for col in columns:
    table.heading(col, text=col, anchor="center")

table.column("Token Type", width=120, anchor="center")
table.column("Classification", width=250, anchor="center")
table.column("Symbol", width=350, anchor="center")

table.pack(pady=10, fill="both", expand=True)

window.mainloop()