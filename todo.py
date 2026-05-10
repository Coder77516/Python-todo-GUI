import tkinter as tk
from tkinter import messagebox

# ---------- Decorator ----------
def log_action(func):
    def wrapper(*args, **kwargs):
        print("Task status updated.")
        return func(*args, **kwargs)
    return wrapper


# ---------- OOP Class ----------
class TodoProductivityApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Daily To-Do & Productivity Tracker")

        self.tasks = []  # list of (task_text, IntVar)

        # -------- Task Entry --------
        tk.Label(root, text="Enter Task:").grid(row=0, column=0, padx=5, pady=5)

        self.task_entry = tk.Entry(root, width=35)
        self.task_entry.grid(row=0, column=1, padx=5)

        tk.Button(root, text="Add Task", command=self.add_task)\
            .grid(row=0, column=2, padx=5)

        # -------- Tasks Frame --------
        self.task_frame = tk.Frame(root)
        self.task_frame.grid(row=1, columnspan=3, pady=10)

        # -------- Productivity --------
        self.productivity_label = tk.Label(
            root, text="Productivity: 0%", font=("Arial", 12, "bold")
        )
        self.productivity_label.grid(row=2, columnspan=3, pady=10)

    # ---------- Add Task ----------
    def add_task(self):
        task = self.task_entry.get()

        # Assertion
        assert task.strip() != "", "Task cannot be empty"

        var = tk.IntVar()
        cb = tk.Checkbutton(
            self.task_frame,
            text=task,
            variable=var,
            command=self.update_productivity
        )
        cb.pack(anchor="w")

        self.tasks.append(var)
        self.task_entry.delete(0, tk.END)
        self.update_productivity()

    # ---------- Productivity Calculation ----------
    @log_action
    def update_productivity(self):
        total_tasks = len(self.tasks)
        if total_tasks == 0:
            productivity = 0
        else:
            completed = sum(var.get() for var in self.tasks)
            productivity = int((completed / total_tasks) * 100)

        self.productivity_label.config(
            text=f"Productivity: {productivity}%"
        )


# ---------- Run App ----------
root = tk.Tk()
app = TodoProductivityApp(root)
root.mainloop()