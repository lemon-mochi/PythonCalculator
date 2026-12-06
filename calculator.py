import tkinter as tk
from number import Number
from functions import *


class Calculator:

    def update_text_box(self, str):
        self.text_box.config(state=tk.NORMAL)
        self.text_box.delete("1.0", tk.END)
        self.text_box.insert("1.0", f"{str}")
        self.text_box.config(state="disabled")

    def clear(self):
        self.first = None
        self.second = None
        self.selected_command = None
        self.result = None
        self.update_text_box("")

    def command(self, symbol):
        self.selected_command = symbol

    def add_val(self, value):

        if self.selected_command is None:
            # still working on first number
            if self.first is None:
                self.first = Number()

            self.first.add_digit(value)
            self.update_text_box(self.first.as_str)
        else:
            # move to second value
            if self.second is None:
                self.second = Number()

            self.second.add_digit(value)
            self.update_text_box(self.second.as_str)

    def negate(self):
        if self.selected_command is None:
            # still working on first number
            if self.first is None:
                # negative symbol must be first
                self.first = Number()
                self.first.negate()

            self.update_text_box(self.first.as_str)

        else:
            # move to second value
            if self.second is None:
                # negative symbol must be first
                self.second = Number()
                self.second.negate()

            self.update_text_box(self.second.as_str)

    def calculate(self):
        if self.selected_command is None:
            if self.first is None:
                self.clear()
                self.update_text_box("Error")
                return
            else:
                self.result = self.first
                self.update_text_box(self.result.as_str)
                return

        if self.second is None:
            self.clear()
            self.update_text_box("Error")
            return

        if self.selected_command == "+":
            self.result = add_nums(self.first, self.second)

        elif self.selected_command == "-":
            self.result = sub_nums(self.first, self.second)

        elif self.selected_command == "*":
            self.result = mult_nums(self.first, self.second)

        elif self.selected_command == "/":
            self.result = div_nums(self.first, self.second)

        elif self.selected_command == "**":
            self.result = power_nums(self.first, self.second)

        elif self.selected_command == "&":
            self.result = and_nums(self.first, self.second)

        elif self.selected_command == "|":
            self.result = or_nums(self.first, self.second)

        elif self.selected_command == "^":
            self.result = xor_nums(self.first, self.second)

        self.first = self.result
        self.second = None
        self.update_text_box(self.result.as_str)

    def set_period(self):
        if self.selected_command is None:
            # still working on first number
            if self.first is None:
                self.first = Number()
            self.first.add_period()
            self.update_text_box(self.first.as_str)
        else:
            # moved on to second number
            if self.second is None:
                self.second = Number()
            self.second.add_period()
            self.update_text_box(self.second.as_str)

    def __init__(self):
        self.first = None
        self.second = None
        self.selected_command = None

        # Create the main window
        self.root = tk.Tk()
        self.root.title("Basic Calculator")
        self.root.geometry("1280x720")
        self.root.columnconfigure(0, weight=1)

        top_frame = tk.Frame(self.root)
        top_frame.pack()

        self.info = tk.Text(top_frame, height=5, width=40)
        self.info.insert(
            "1.0",
            "Only one operation at a time is supported. ** is for power," \
            " while ^ is for bitwise XOR. For **, " \
            "the power value only supports positive integers. " \
            "All bitwise operators support positive integers only.",
        )
        self.info.config(state="disabled")
        self.info.pack(padx=10, pady=10)

        self.text_box = tk.Text(top_frame, height=5, width=40)
        self.text_box.insert("1.0", "")
        self.text_box.config(state="disabled")

        self.text_box.pack(padx=10, pady=10)

        buttons = []

        bottom_frame = tk.Frame(self.root)
        bottom_frame.pack()

        button = tk.Button(bottom_frame, text="0", command=lambda x=0: self.add_val(x))

        button.grid(row=3, column=0, columnspan=2, sticky="ew")

        for i in range(1, 10):
            button = tk.Button(
                bottom_frame, text=f"{i}", command=lambda x=i: self.add_val(x)
            )
            button.grid(row=(i - 1) // 3, column=(i - 1) % 3, sticky="w")
            buttons.append(button)

        plus_button = tk.Button(
            bottom_frame, text="+", command=lambda: self.command("+")
        )
        minus_button = tk.Button(
            bottom_frame, text="-", command=lambda: self.command("-")
        )
        times_button = tk.Button(
            bottom_frame, text="*", command=lambda: self.command("*")
        )
        div_button = tk.Button(
            bottom_frame, text="/", command=lambda: self.command("/")
        )

        power_button = tk.Button(
            bottom_frame, text="**", command=lambda: self.command("**")
        )
        and_button = tk.Button(
            bottom_frame, text="&", command=lambda: self.command("&")
        )
        or_button = tk.Button(bottom_frame, text="|", command=lambda: self.command("|"))
        xor_button = tk.Button(
            bottom_frame, text="^", command=lambda: self.command("^")
        )

        period_button = tk.Button(
            bottom_frame, text=".", command=lambda: self.set_period()
        )
        negate_button = tk.Button(
            bottom_frame, text="(-)", command=lambda: self.negate()
        )
        clear_button = tk.Button(bottom_frame, text="CE", command=lambda: self.clear())
        equal_button = tk.Button(
            bottom_frame, text="=", command=lambda: self.calculate()
        )

        plus_button.grid(row=0, column=3, sticky="w")
        minus_button.grid(row=1, column=3, sticky="w")
        times_button.grid(row=2, column=3, sticky="w")
        div_button.grid(row=3, column=3, sticky="w")
        period_button.grid(row=3, column=2, sticky="w")
        negate_button.grid(row=4, column=0, sticky="w")
        clear_button.grid(row=4, column=1, sticky="w")
        equal_button.grid(row=4, column=2, columnspan=2, sticky="ew")
        power_button.grid(row=0, column=4, sticky="w")
        and_button.grid(row=1, column=4, sticky="w")
        or_button.grid(row=2, column=4, sticky="w")
        xor_button.grid(row=3, column=4, sticky="w")
