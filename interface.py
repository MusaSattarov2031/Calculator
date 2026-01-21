import tkinter as tk
from logic import calc

class Interface():
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Calculator")
        
        self.widgets()
        self.root.mainloop()
    
    def widgets(self):
        self.expression = tk.StringVar(self.root, value = "")
        self.display = tk.Label(self.root, textvariable=self.expression)
        self.display.grid(row=0, column =0,columnspan=4)

        self.show_result_button = tk.Button(self.root, text="=", command=self.execute)
        self.show_result_button.grid(row=1, column=0)
        self.divide_button = tk.Button(self.root, text="/", command=self.divide)
        self.divide_button.grid(row=1, column=1)
        self.multiply_button = tk.Button(self.root, text="*", command=self.multiply)
        self.multiply_button.grid(row=1, column=2)
        self.minus_button = tk.Button(self.root, text="-", command=self.minus)
        self.minus_button.grid(row=1, column=3)
        self.plus_button = tk.Button(self.root, text="+", command=self.plus)
        self.plus_button.grid(row=2, column=0)
        self.nine_button = tk.Button(self.root, text="9", command=self.nine_entry)
        self.nine_button.grid(row=2, column=1)
        self.eight_button = tk.Button(self.root, text="8", command=self.eight_entry)
        self.eight_button.grid(row=2, column=2)
        self.seven_button = tk.Button(self.root, text="7", command=self.seven_entry)
        self.seven_button.grid(row=2, column=3)
        self.six_button = tk.Button(self.root, text="6", command=self.six_entry)
        self.six_button.grid(row=3, column=0)
        self.five_button = tk.Button(self.root, text="5", command=self.five_entry)
        self.five_button.grid(row=3, column=1)
        self.four_button = tk.Button(self.root, text="4", command=self.four_entry)
        self.four_button.grid(row=3, column=2)
        self.three_button = tk.Button(self.root, text="3", command=self.three_entry)
        self.three_button.grid(row=3, column=3)
        self.two_button = tk.Button(self.root, text="2", command=self.two_entry)
        self.two_button.grid(row=4, column=0)
        self.one_button = tk.Button(self.root, text="1", command=self.one_entry)
        self.one_button.grid(row=4, column=1)
        self.zero_button = tk.Button(self.root, text="0", command=self.zero_entry)
        self.zero_button.grid(row=4, column=2)
        self.float_button = tk.Button(self.root, text=".", command=self.float_entry)
        self.float_button.grid(row=4, column=3)

    

    def execute(self):
        pass

    def divide(self):
        pass

    def multiply(self):
        pass

    def minus(self):
        pass

    def plus(self):
        pass

    def nine_entry(self):
        pass

    def eight_entry(self):
        pass

    def seven_entry(self):
        pass

    def six_entry(self):
        pass

    def five_entry(self):
        pass

    def four_entry(self):
        pass

    def three_entry(self):
        pass

    def two_entry(self):
        pass

    def one_entry(self):
        pass

    def zero_entry(self):
        pass

    def float_entry(self):
        pass
