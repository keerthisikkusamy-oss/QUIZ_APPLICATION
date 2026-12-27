import tkinter as tk
from tkinter import messagebox

QUESTIONS = [
    ("Which language is widely used in Data Science?", ["HTML", "Python", "CSS", "XML"], "Python"),
    ("What does CPU stand for?", ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Control Processing User"], "Central Processing Unit"),
    ("Which SQL command retrieves data?", ["INSERT", "UPDATE", "SELECT", "DELETE"], "SELECT"),
    ("What is the full form of AI?", ["Automatic Information", "Artificial Intelligence", "Advanced Internet", "Applied Integration"], "Artificial Intelligence"),
    ("Which symbol starts a Python single-line comment?", ["//", "#", "<!--", "**"], "#"),
    ("Which Python library is used for tabular data?", ["Pandas", "Turtle", "Tkinter", "Random"], "Pandas"),
    ("Which is a relational database?", ["MySQL", "Photoshop", "PowerPoint", "Notepad"], "MySQL"),
    ("What is the result of 5 // 2?", ["2.5", "3", "2", "1"], "2"),
    ("Which chart compares categories?", ["Bar chart", "Network cable", "Text file", "Code editor"], "Bar chart"),
    ("Which Python type stores True or False?", ["str", "list", "bool", "float"], "bool"),
]

class QuizApp:
    BG = "#F3F5FB"
    NAVY = "#172554"
    PURPLE = "#6558D3"
    WHITE = "#FFFFFF"
    TEXT = "#202A44"
    MUTED = "#74809A"

    def __init__(self, root):
        self.root = root
        self.root.title("QuizUp - Knowledge Challenge")
        self.root.geometry("850x620")
        self.root.minsize(720, 560)
        self.root.configure(bg=self.BG)
        self.timer_id = None
        self.start_screen()

    def clear(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        for w in self.root.winfo_children():
            w.destroy()

    def header(self, parent):
        bar = tk.Frame(parent, bg=self.NAVY, height=65)
        bar.pack(fill="x")
        bar.pack_propagate(False)
        tk.Label(bar, text="✦  QUIZUP", bg=self.NAVY, fg=self.WHITE,
                 font=("Segoe UI", 19, "bold")).pack(side="left", padx=24, pady=14)
        tk.Label(bar, text="LEARN  •  THINK  •  WIN", bg=self.NAVY, fg="#C7D2FE",
                 font=("Segoe UI", 9, "bold")).pack(side="right", padx=24)

    def button(self, parent, text, command, bg=None, fg=None):
        return tk.Button(parent, text=text, command=command,
                         bg=bg or self.PURPLE, fg=fg or self.WHITE,
                         activebackground="#5144B8", activeforeground=self.WHITE,
                         relief="flat", bd=0, cursor="hand2",
                         font=("Segoe UI", 11, "bold"), padx=22, pady=12)

    def start_screen(self):
        self.clear()
        page = tk.Frame(self.root, bg=self.BG)
        page.pack(fill="both", expand=True, padx=30, pady=25)
        self.header(page)
        card = tk.Frame(page, bg=self.WHITE)
        card.pack(fill="both", expand=True, pady=20)
        tk.Label(card, text="Ready for a challenge?", bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 27, "bold")).pack(pady=(75, 12))
        tk.Label(card, text="Test your knowledge with 10 quick questions.",
                 bg=self.WHITE, fg=self.MUTED, font=("Segoe UI", 12)).pack()
        tk.Label(card, text="10 QUESTIONS     •     15 SECONDS EACH     •     MULTIPLE CHOICE",
                 bg="#F3F1FF", fg=self.PURPLE, font=("Segoe UI", 10, "bold"),
                 padx=20, pady=18).pack(pady=38)
        self.button(card, "START QUIZ  →", self.begin).pack()
        tk.Label(card, text="Select one answer before the timer ends.",
                 bg=self.WHITE, fg=self.MUTED, font=("Segoe UI", 9)).pack(pady=20)

    def begin(self):
        self.index = 0
        self.score = 0
        self.answers = []
        self.show_question()

    def show_question(self):
        self.clear()
        self.choice = tk.StringVar(value="")
        self.remaining = 15
        page = tk.Frame(self.root, bg=self.BG)
        page.pack(fill="both", expand=True, padx=30, pady=25)
        self.header(page)

        top = tk.Frame(page, bg=self.BG)
        top.pack(fill="x", pady=16)
        tk.Label(top, text=f"QUESTION {self.index + 1} OF {len(QUESTIONS)}",
                 bg=self.BG, fg=self.MUTED, font=("Segoe UI", 10, "bold")).pack(side="left")
        self.clock = tk.Label(top, text="15 seconds", bg=self.BG, fg="#D94B58",
                              font=("Segoe UI", 12, "bold"))
        self.clock.pack(side="right")

        card = tk.Frame(page, bg=self.WHITE, padx=30, pady=28)
        card.pack(fill="both", expand=True)
        question, options, answer = QUESTIONS[self.index]
        tk.Label(card, text=question, bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 17, "bold"), wraplength=700,
                 justify="left").pack(anchor="w", pady=(5, 22))

        for option in options:
            tk.Radiobutton(card, text=option, value=option, variable=self.choice,
                           indicatoron=0, anchor="w", padx=16, pady=12,
                           bg="#F5F6FB", fg=self.TEXT, selectcolor="#EAE7FF",
                           activebackground="#EAE7FF", relief="flat", bd=0,
                           font=("Segoe UI", 11), cursor="hand2",
                           wraplength=650, justify="left").pack(fill="x", pady=6)

        footer = tk.Frame(page, bg=self.BG)
        footer.pack(fill="x", pady=14)
        tk.Label(footer, text="Choose the best answer", bg=self.BG,
                 fg=self.MUTED, font=("Segoe UI", 9)).pack(side="left")
        label = "SEE RESULTS  →" if self.index == len(QUESTIONS) - 1 else "NEXT QUESTION  →"
        self.button(footer, label, self.next_question).pack(side="right")
        self.tick()

    def tick(self):
        self.clock.config(text=f"⏱  {self.remaining} seconds")
        if self.remaining == 0:
            self.answers.append("")
            self.index += 1
            if self.index == len(QUESTIONS):
                self.results()
            else:
                self.show_question()
            return
        self.remaining -= 1
        self.timer_id = self.root.after(1000, self.tick)

    def next_question(self):
        if not self.choice.get():
            messagebox.showwarning("Select an answer", "Please choose an option.")
            return
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        chosen = self.choice.get()
        self.answers.append(chosen)
        if chosen == QUESTIONS[self.index][2]:
            self.score += 1
        self.index += 1
        if self.index == len(QUESTIONS):
            self.results()
        else:
            self.show_question()

    def results(self):
        self.clear()
        page = tk.Frame(self.root, bg=self.BG)
        page.pack(fill="both", expand=True, padx=30, pady=25)
        self.header(page)
        card = tk.Frame(page, bg=self.WHITE)
        card.pack(fill="both", expand=True, pady=20)
        percent = round(self.score / len(QUESTIONS) * 100)
        message = "Excellent work!" if percent >= 80 else "Good effort!" if percent >= 50 else "Keep practising!"
        tk.Label(card, text="QUIZ COMPLETED", bg=self.WHITE, fg=self.MUTED,
                 font=("Segoe UI", 10, "bold")).pack(pady=(45, 8))
        tk.Label(card, text=message, bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 25, "bold")).pack(pady=5)
        tk.Label(card, text=f"{self.score} / {len(QUESTIONS)}", bg=self.WHITE,
                 fg=self.PURPLE, font=("Segoe UI", 42, "bold")).pack(pady=8)
        tk.Label(card, text=f"Your score: {percent}%", bg=self.WHITE,
                 fg=self.MUTED, font=("Segoe UI", 12)).pack()
        tk.Label(card, text=f"Correct: {self.score}     |     Incorrect / unanswered: {len(QUESTIONS) - self.score}",
                 bg="#F3F1FF", fg=self.PURPLE, font=("Segoe UI", 11, "bold"),
                 padx=18, pady=16).pack(pady=25)
        row = tk.Frame(card, bg=self.WHITE)
        row.pack()
        self.button(row, "PLAY AGAIN", self.begin).pack(side="left", padx=8)
        self.button(row, "EXIT", self.root.destroy, bg="#E9ECF4", fg=self.TEXT).pack(side="left", padx=8)

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()