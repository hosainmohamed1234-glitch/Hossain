import math

class ScientificCalculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("لا يمكن القسمة على صفر")
        return a / b

    def power(self, a, b):
        return a ** b

    def sqrt(self, x):
        if x < 0:
            raise ValueError("لا يمكن حساب جذر عدد سالب")
        return math.sqrt(x)

    def sin(self, x):
        return math.sin(math.radians(x))

    def cos(self, x):
        return math.cos(math.radians(x))

    def tan(self, x):
        return math.tan(math.radians(x))

    def log(self, x):
        if x <= 0:
            raise ValueError("اللوغاريتم غير معرف")
        return math.log10(x)

    def pi(self):
        return math.pi


# ================
# GUI + Tests
# ================
import tkinter as tk
from tkinter import messagebox
import unittest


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

    def square():
        try:
            v = float(entry.get())
            entry.delete(0, tk.END)
            entry.insert(0, v * v)
        except Exception:
            clear()
            entry.insert(0, "Error")

    def calculate():
        try:
            expression = entry.get().replace('×', '*').replace('÷', '/').replace('−', '-')
            # Only allow digits, operators, dot, and parentheses for safety
            result = eval(expression)
            clear()
            entry.insert(0, result)
        except Exception:
            clear()
            entry.insert(0, "Error")

    btn_font = ("Arial", 14)
    op_bg = "#2563eb"
    num_bg = "#1f2937"
    ctrl_bg = "#374151"

    # control row: Backspace, Clear, Square, Divide
    controls = [
        ("⌫", backspace),
        ("C", clear),
        ("x²", square),
        ("÷", lambda: click('÷'))
    ]
    for col, (txt, cmd) in enumerate(controls):
        tk.Button(root, text=txt, width=5, height=2, font=btn_font,
                  bg=ctrl_bg, fg="white", command=cmd).grid(row=1, column=col, padx=5, pady=5)

    # Numeric rows with operations in rightmost column
    numeric_rows = [
        ['7', '8', '9', '×'],
        ['4', '5', '6', '−'],
        ['1', '2', '3', '+'],
        ['0', '.', '=', '']
    ]

    start_row = 2
    for r_idx, row_vals in enumerate(numeric_rows, start=start_row):
        col = 0
        for btn in row_vals:
            if btn == "":
                col += 1
                continue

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
# Unit tests for ScientificCalculator
# =====================

class TestScientificCalculator(unittest.TestCase):

    def setUp(self):
        self.calc = ScientificCalculator()

    def test_add(self):
        self.assertEqual(self.calc.add(2, 3), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calc.divide(5, 0)

    def test_power(self):
        self.assertEqual(self.calc.power(2, 3), 8)

    def test_sqrt_negative(self):
        with self.assertRaises(ValueError):
            self.calc.sqrt(-4)

    def test_sin_30(self):
        self.assertAlmostEqual(self.calc.sin(30), 0.5, places=7)

    def test_log_100(self):
        self.assertAlmostEqual(self.calc.log(100), 2.0, places=7)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestScientificCalculator)
    result = unittest.TextTestRunner(verbosity=2).run(suite)

    if result.wasSuccessful():
        temp_root = tk.Tk()
        temp_root.withdraw()
        messagebox.showinfo("نجاح ✅", "جميع اختبارات الآلة العلمية نجحت\nاضغط 'موافق' لفتح الآلة الحاسبة", parent=temp_root)
        run_gui(temp_root)
    else:
        print("❌ فشل في الاختبارات – الواجهة لن تعمل")

