import tkinter as tk

# =====================
# Calculator Functions
# =====================

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error"
    return a / b


# =====================
# GUI Calculator
# =====================

def run_gui(root=None):
    own_root = False
    if root is None:
        root = tk.Tk()
        own_root = True
    else:
        root.deiconify()

    root.title("🧮 Calculator")
    root.geometry("320x420")
    root.resizable(False, False)
    root.configure(bg="#0f172a")

    entry = tk.Entry(root, width=18, font=("Arial", 22), borderwidth=3, relief="ridge",
                     justify="right", bg="#0b1220", fg="white", insertbackground="white")
    entry.grid(row=0, column=0, columnspan=4, padx=10, pady=12)

    def click(value):
        entry.insert(tk.END, value)

    def clear():
        entry.delete(0, tk.END)

    def backspace():
        cur = entry.get()
        if cur:
            entry.delete(len(cur)-1, tk.END)

    def plus_minus():
        cur = entry.get()
        if not cur:
            return
        if cur.startswith('-'):
            entry.delete(0)
        else:
            entry.insert(0, '-')

    def percent():
        try:
            val = eval(entry.get())
            val = val / 100
            clear()
            entry.insert(0, val)
        except:
            clear()
            entry.insert(0, "Error")

    def calculate():
        try:
            expression = entry.get().replace('×', '*').replace('÷', '/').replace('−', '-')
            result = eval(expression)
            clear()
            entry.insert(0, result)
        except:
            clear()
            entry.insert(0, "Error")

    btn_font = ("Arial", 14)
    op_bg = "#2563eb"
    num_bg = "#1f2937"
    ctrl_bg = "#374151"
    # Standard calculator layout
    # Control row (just below entry)
    controls = [
        ("⌫", backspace),
        ("C", clear),
        ("±", plus_minus),
        ("%", percent)
    ]
    for col, (txt, cmd) in enumerate(controls):
        tk.Button(root, text=txt, width=5, height=2, font=btn_font,
                  bg=ctrl_bg, fg="white", command=cmd).grid(row=1, column=col, padx=5, pady=5)

    # Numeric rows: standard layout with operations in the rightmost column
    numeric_rows = [
        ['7', '8', '9', '÷'],
        ['4', '5', '6', '×'],
        ['1', '2', '3', '−'],
        ['0', '.', '=', '+']
    ]

    start_row = 2
    for r_idx, row_vals in enumerate(numeric_rows, start=start_row):
        col = 0
        for btn in row_vals:
            if btn == "=":
                tk.Button(root, text=btn, width=5, height=2, font=btn_font,
                          bg=op_bg, fg="white", command=calculate).grid(row=r_idx, column=col, padx=5, pady=5)
            elif btn in ('+', '−', '×', '÷'):
                tk.Button(root, text=btn, width=5, height=2, font=btn_font,
                          bg=op_bg, fg="white", command=lambda b=btn: click(b)).grid(row=r_idx, column=col, padx=5, pady=5)
            else:
                tk.Button(root, text=btn, width=5, height=2, font=btn_font,
                          bg=num_bg, fg="white", command=lambda b=btn: click(b)).grid(row=r_idx, column=col, padx=5, pady=5)
            col += 1

    root.mainloop()


# =====================
# Main Execution
# =====================

if __name__ == "__main__":
    run_gui()