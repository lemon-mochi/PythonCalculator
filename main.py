import tkinter as tk


class Calculator:

    def update_text_box(self, string):
        self.text_box.config(state=tk.NORMAL)
        self.text_box.delete("1.0", tk.END)
        self.text_box.insert("1.0", f"{string}")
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

        if (self.selected_command is None):
            # still working on first number
            if (self.first is None):
                self.first = value
            else:
                self.first *= 10
                self.first += value
            self.update_text_box(self.first)
        else:
            # move to second value
            if (self.second is None):
                self.second = value
            else:
                self.second *= 10
                self.second += value
            self.update_text_box(self.second)

    def calculate(self):
        if self.selected_command is None:
            if self.first is None:
                self.clear()
                self.result = "Error"
                self.update_text_box(self.result)
                return
            else:
                self.result = str(self.first)
                self.update_text_box(self.result)
                return

        if self.second is None:
            self.clear()
            self.result = "Error"
            return

        if self.selected_command == "+":
            self.result = str(self.first + self.second)
            self.first = self.result
            self.second = None

        elif self.selected_command == "-":
            self.result = str(self.first + self.second)
            self.first = self.result
            self.second = None

        elif self.selected_command == "*":
            self.result = str(self.first * self.second)
            self.first = self.result
            self.second = None

        else:
            self.result = str(self.first / self.second)
            self.first = self.result
            self.second = None

        self.update_text_box(self.result)


    def __init__(self):
        self.first = None
        self.second = None
        self.selected_command = None

        # Create the main window
        self.root = tk.Tk()
        self.root.title("Basic Calculator")
        self.root.geometry("1280x720")

        self.text_box = tk.Text(self.root, height=5, width=40)
        self.text_box.insert("1.0", "")
        self.text_box.config(state="disabled")

        self.text_box.pack(padx=10, pady=10)

        buttons = []

        for i in range(10):
            button = tk.Button(
                self.root,
                text=f"{i}",
                command=lambda x=i: self.add_val(x)
            )
            button.pack()
            buttons.append(button)


        plus_button = tk.Button(self.root, text="+", command=lambda: self.command("+"))
        minus_button = tk.Button(self.root, text="-", command=lambda: self.command("-"))
        times_button = tk.Button(self.root, text="*", command=lambda: self.command("*"))
        div_button = tk.Button(self.root, text="/", command=lambda: self.command("/"))
        equal_button = tk.Button(self.root, text="=", command=lambda: self.calculate())
        clear_button = tk.Button(self.root, text="CE", command=lambda: self.clear())

        plus_button.pack()
        minus_button.pack()
        times_button.pack()
        div_button.pack()
        equal_button.pack()
        clear_button.pack()


calc = Calculator()
# Start the event loop to keep the window open
calc.root.mainloop()
