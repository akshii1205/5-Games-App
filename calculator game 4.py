import tkinter as tk

def click(btn_text):
    current = entry.get()
    if btn_text == "=":
        try:
            result = str(eval(current))
        except Exception:
            result = "Error"
        entry.delete(0, tk.END)
        entry.insert(0, result)
    elif btn_text == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, btn_text)

root = tk.Tk()
root.title("Calculator")
root.geometry("320x420")
root.configure(bg="#222222")  # Dark background

entry = tk.Entry(root, font=("Arial", 24), borderwidth=2, relief="groove", justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="nsew")

buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("C",4,2), ("+",4,3),
    ("(",5,0), (")",5,1), ("n",5,2), ("=",5,3)
]

for (text, row, col) in buttons:
    def cmd(x=text):
        if x == "n":
            entry.insert(tk.END, "**")
        else:
            click(x)
    tk.Button(root, text=text, width=5, height=2, font=("Arial", 18), command=cmd).grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

for i in range(6):
    root.grid_rowconfigure(i, weight=1)
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

root.mainloop()