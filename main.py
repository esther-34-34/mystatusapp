import tkinter as tk
from tkinter import messagebox, ttk

class VariableMasterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Variable Master v2.0 - Desktop Edition")
        self.root.geometry("450x650")
        self.root.configure(bg="#1e1e2f")

        # Define Styles
        self.bg_color = "#1e1e2f"
        self.card_color = "#242629"
        self.accent_color = "#7f5af0"
        self.text_color = "#fffffe"
        self.secondary_text = "#94a1b2"

        self.setup_ui()

    def setup_ui(self):
        """Creates the visual elements of the app"""
        # Header
        header = tk.Label(
            self.root, text="VARIABLE MASTER v2.0", 
            bg=self.bg_color, fg=self.accent_color,
            font=("Arial", 18, "bold"), pady=20
        )
        header.pack()

        # Input Container
        container = tk.Frame(self.root, bg=self.card_color, Padx=20, pady=20)
        container.pack(fill="both", expand=True, padx=20, pady=10)

        # Helper to create labels and entries
        self.inputs = {}
        fields = [
            ("Full Name (String)", "name"),
            ("Age (Integer)", "age"),
            ("Monthly Income (Float)", "income"),
            ("Exam Score (0-100)", "score")
        ]

        for label_text, key in fields:
            lbl = tk.Label(container, text=label_text.upper(), bg=self.card_color, 
                        fg=self.secondary_text, font=("Arial", 8, "bold"))
            lbl.pack(anchor="w", pady=(10, 0))
            
            entry = tk.Entry(container, bg="#2d2f34", fg="white", insertBackground="white",
                            relief="flat", font=("Arial", 11))
            entry.pack(fill="x", Ipady=8, pady=(2, 10))
            self.inputs[key] = entry

        # Result Display Box
        self.result_label = tk.Label(
            container, text="System waiting for input...",
            bg="#16161a", fg=self.secondary_text, font=("Courier", 10, "italic"),
            height=6, width=40, relief="solid", bd=1, wrapLength=350, justify="left", anchor="nw", padx=10, pady=10
        )
        self.result_label.pack(fill="x", pady=20)

        # Buttons
        self.add_button("1. SHOW PROFILE", self.show_profile, self.accent_color)
        self.add_button("2. CALC YEARLY INCOME", self.calculate_income, self.accent_color)
        self.add_button("3. CHECK GRADE", self.check_grade, self.accent_color)
        self.add_button("4. GENERATE SUMMARY", self.generate_summary, "#2cb67d")
        self.add_button("CLEAR ALL", self.clear_fields, "#ef4565")

    def add_button(self, text, command, color):
        btn = tk.Button(
            self.root, text=text, command=command, bg=color, fg="white",
            font=("Arial", 10, "bold"), relief="flat", activebackground="#6b46e5",
            cursor="hand2", pady=8
        )
        btn.pack(fill="x", padx=40, pady=4)

    def update_display(self, msg, color="#cbd5e1"):
        self.result_label.config(text=msg, fg=color, font=("Courier", 10, "bold"))

    def show_profile(self):
        name = self.inputs['name'].get().strip()
        age = self.inputs['age'].get().strip()
        if not name or not age:
            messagebox.showwarning("Input Error", "Please fill Name and Age!")
            return
        
        msg = f"👤 USER PROFILE\n----------------\nName: {name}\nAge: {age} years old\nStatus: Active Member"
        self.update_display(msg)

    def calculate_income(self):
        try:
            income_str = self.inputs['income'].get()
            income = float(income_str)
            yearly = income * 12
            tax = yearly * 0.10
            msg = (f"💰 FINANCIAL REPORT\n----------------\n"
                   f"Monthly: ₦{income:,.2f}\n"
                   f"Yearly Gross: ₦{yearly:,.2f}\n"
                   f"Est. Tax (10%): ₦{tax:,.2f}")
            self.update_display(msg, "#2cb67d")
        except ValueError:
            messagebox.showerror("Math Error", "Please enter a valid number for Income!")

    def check_grade(self):
        try:
            score_str = self.inputs['score'].get()
            score = float(score_str)
            if not (0 <= score <= 100):
                raise ValueError
            
            if score >= 70: grade, color = "A - Distinction", "#2cb67d"
            elif score >= 60: grade, color = "B - Upper Credit", "#7f5af0"
            elif score >= 50: grade, color = "C - Lower Credit", "#ff8906"
            else: grade, color = "F - Fail", "#ef4565"

            msg = f"📝 ACADEMIC RESULT\n----------------\nScore: {score}%\nGrade: {grade}"
            self.update_display(msg, color)
        except ValueError:
            messagebox.showerror("Score Error", "Score must be a number between 0 and 100")

    def generate_summary(self):
        name = self.inputs['name'].get().strip()
        try:
            income_val = self.inputs['income'].get()
            income = float(income_val or 0)
            if not name:
                messagebox.showwarning("Input Error", "Enter a name first!")
                return
            bracket = 'High' if income > 100000 else 'Standard'
            msg = (f"📊 COMPLETE DATA SUMMARY\n====================\n"
                f"Subject: {name}\n"
                f"Income bracket: {bracket}\n"
                f"Verification: Data Processed Successfully.")
            self.update_display(msg, "#7f5af0")
        except ValueError:
            messagebox.showerror("Error", "Income must be a valid number.")

    def clear_fields(self):
        for entry in self.inputs.values():
            entry.delete(0, tk.END)
        self.result_label.config(text="System reset. Ready for new input...", 
                                fg=self.secondary_text, font=("Courier", 10, "italic"))

if __name__ == "__main__":
    root = tk.Tk()
    app = VariableMasterApp(root)
    root.mainloop()