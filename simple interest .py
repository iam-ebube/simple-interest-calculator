import tkinter as tk

class SimpleInterestCalculator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Simple Interest Calculator")

        # Create input fields
        self.principal_label = tk.Label(self.window, text="Principal:")
        self.principal_label.grid(row=0, column=0, padx=5, pady=5, sticky="nsew")
        self.principal_entry = tk.Entry(self.window)
        self.principal_entry.grid(row=0, column=1, padx=5, pady=5, sticky="nsew")

        self.rate_label = tk.Label(self.window, text="Rate (%):")
        self.rate_label.grid(row=1, column=0, padx=5, pady=5, sticky="nsew")
        self.rate_entry = tk.Entry(self.window)
        self.rate_entry.grid(row=1, column=1, padx=5, pady=5, sticky="nsew")

        self.time_label = tk.Label(self.window, text="Time (years):")
        self.time_label.grid(row=2, column=0, padx=5, pady=5, sticky="nsew")
        self.time_entry = tk.Entry(self.window)
        self.time_entry.grid(row=2, column=1, padx=5, pady=5, sticky="nsew")

        # Create calculate button
        self.calculate_button = tk.Button(self.window, text="Calculate", command=self.calculate_interest)
        self.calculate_button.grid(row=3, column=0, columnspan=2, padx=5, pady=5, sticky="nsew")

        # Create result label
        self.result_label = tk.Label(self.window, text="Result:")
        self.result_label.grid(row=4, column=0, padx=5, pady=5, sticky="nsew")
        self.result_value = tk.Label(self.window, text="")
        self.result_value.grid(row=4, column=1, padx=5, pady=5, sticky="nsew")

        # Configure rows and columns to expand
        for i in range(5):
            self.window.grid_rowconfigure(i, weight=1)
        for i in range(2):
            self.window.grid_columnconfigure(i, weight=1)

    def calculate_interest(self):
        try:
            principal = float(self.principal_entry.get())
            rate = float(self.rate_entry.get())
            time = float(self.time_entry.get())
            interest = (principal * rate * time) / 100
            self.result_value.config(text=f"{interest:.2f}")
        except ValueError:
            self.result_value.config(text="Invalid input")

    def run(self):
        self.window.geometry("400x300")  # Set initial window size
        self.window.mainloop()

if __name__== "__main__":
    calculator = SimpleInterestCalculator()

    calculator.run()
