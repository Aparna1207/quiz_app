import tkinter as tk
from tkinter import messagebox
from questions import QUESTIONS


class QuizApplication:

    def __init__(self, root):
        self.root = root
        self.root.title("Python Quiz Application")
        self.root.geometry("800x600")
        self.root.configure(bg="#f4f6f9")

        self.current_question = 0
        self.score = 0
        self.time_left = 15
        self.timer_id = None

        self.selected_option = tk.StringVar()

        self.create_start_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_start_screen(self):
        self.clear_screen()

        title = tk.Label(
            self.root,
            text="Python Quiz Application",
            font=("Arial", 26, "bold"),
            bg="#f4f6f9"
        )
        title.pack(pady=60)

        subtitle = tk.Label(
            self.root,
            text="Test Your Programming Knowledge",
            font=("Arial", 14),
            bg="#f4f6f9"
        )
        subtitle.pack()

        start_btn = tk.Button(
            self.root,
            text="Get Started",
            font=("Arial", 14, "bold"),
            width=20,
            command=self.start_quiz
        )
        start_btn.pack(pady=40)

    def start_quiz(self):
        self.clear_screen()
        self.create_widgets()
        self.load_question()

    def create_widgets(self):

        self.progress_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 12, "bold"),
            bg="#f4f6f9"
        )
        self.progress_label.pack(pady=10)

        self.timer_label = tk.Label(
            self.root,
            text="Time Left: 15",
            font=("Arial", 12, "bold"),
            fg="red",
            bg="#f4f6f9"
        )
        self.timer_label.pack()

        self.question_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 16),
            wraplength=700,
            justify="left",
            bg="#f4f6f9"
        )
        self.question_label.pack(pady=30)

        self.option_buttons = []

        for i in range(4):
            rb = tk.Radiobutton(
                self.root,
                text="",
                variable=self.selected_option,
                value="",
                font=("Arial", 12),
                bg="#f4f6f9",
                anchor="w"
            )
            rb.pack(fill="x", padx=100, pady=5)
            self.option_buttons.append(rb)

        self.next_button = tk.Button(
            self.root,
            text="Next Question",
            font=("Arial", 12, "bold"),
            width=20,
            command=self.next_question
        )
        self.next_button.pack(pady=30)

    def load_question(self):

        if self.current_question >= len(QUESTIONS):
            self.show_result()
            return

        question = QUESTIONS[self.current_question]

        self.progress_label.config(
            text=f"Question {self.current_question + 1} / {len(QUESTIONS)}"
        )

        self.question_label.config(
            text=question["question"]
        )

        self.selected_option.set("")

        for i in range(4):
            self.option_buttons[i].config(
                text=question["options"][i],
                value=question["options"][i]
            )

        self.time_left = 15
        self.update_timer()

    def update_timer(self):

        self.timer_label.config(
            text=f"Time Left: {self.time_left} sec"
        )

        if self.time_left > 0:
            self.time_left -= 1
            self.timer_id = self.root.after(
                1000,
                self.update_timer
            )
        else:
            self.next_question()

    def next_question(self):

        if self.timer_id:
            self.root.after_cancel(self.timer_id)

        selected = self.selected_option.get()

        if selected == QUESTIONS[self.current_question]["answer"]:
            self.score += 1

        self.current_question += 1
        self.load_question()

    def show_result(self):

        percentage = (
            self.score / len(QUESTIONS)
        ) * 100

        if percentage >= 80:
            grade = "Excellent"
        elif percentage >= 60:
            grade = "Good"
        elif percentage >= 40:
            grade = "Average"
        else:
            grade = "Needs Improvement"

        result = (
            f"Score: {self.score}/{len(QUESTIONS)}\n"
            f"Percentage: {percentage:.2f}%\n"
            f"Grade: {grade}"
        )

        retry = messagebox.askyesno(
            "Quiz Completed",
            result + "\n\nDo you want to restart?"
        )

        if retry:
            self.current_question = 0
            self.score = 0
            self.start_quiz()
        else:
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApplication(root)
    root.mainloop()