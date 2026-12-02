import datetime
import tkinter as tk

class TodoApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("My To-Do List")
        self.geometry("500x600")
        self.minsize(400, 500)
        self.configure(bg="#e8f0fe")

        self.tasks = []
        self.create_widgets()

    def create_widgets(self):
        title_label = tk.Label(
            self,
            text="My To-Do List",
            font=("Segoe UI", 20, "bold"),
            bg="white",
            fg="#222222",
            pady=15, )
        title_label.pack(fill="x")

        date_label = tk.Label(
            self,
            text=datetime.date.today().strftime("%A, %d %B %Y"),
            font=("Segoe UI", 12),
            bg="#e8f0fe",
            fg="#7f8c8d", )
        date_label.pack(pady=10)

        input_frame = tk.Frame(self, bg="#e8f0fe")
        input_frame.pack(fill="x", padx=20)

        self.task_entry = tk.Entry(input_frame, font=("Segoe UI", 12))
        self.task_entry.pack(side="left", fill="x", expand=True, ipady=5)
        self.task_entry.bind("<Return>", self.on_enter_key)

        add_button = tk.Button(
            input_frame,
            text="Add",
            width=8,
            command=self.add_task,)
        add_button.pack(side="left", padx=(10, 0))

        self.task_listbox = tk.Listbox(
            self,
            font=("Segoe UI", 12),
            bd=0,
            highlightthickness=0,
            activestyle="none",
            exportselection=False,
            selectbackground="#4f8cff", )
        self.task_listbox.pack(fill="both", expand=True, padx=20, pady=15)

        button_frame = tk.Frame(self, bg="#e8f0fe")
        button_frame.pack(pady=(0, 15))

        complete_button = tk.Button(
            button_frame, text="Complete", width=10, command=self.toggle_task )
        complete_button.pack(side="left", padx=4)

        delete_button = tk.Button(
            button_frame, text="Delete", width=10, command=self.delete_task )
        delete_button.pack(side="left", padx=4)

        clear_button = tk.Button(
            button_frame, text="Clear All", width=10, command=self.clear_all)
        clear_button.pack(side="left", padx=4)

    def on_enter_key(self, event):
        self.add_task()

    def add_task(self):
        title = self.task_entry.get().strip()

        if title == "":
            return

        self.tasks.append({"title": title, "completed": False})
        self.task_entry.delete(0, tk.END)
        self.refresh_list()

    def get_selected_index(self):
        selection = self.task_listbox.curselection()

        if len(selection) == 0:
            return None
        return selection[0]

    def toggle_task(self):
        index = self.get_selected_index()

        if index is None:
            return

        task = self.tasks[index]
        task["completed"] = not task["completed"]
        self.refresh_list()
        self.task_listbox.selection_set(index)

    def delete_task(self):
        index = self.get_selected_index()

        if index is None:
            return

        self.tasks.pop(index)
        self.refresh_list()

    def clear_all(self):
        self.tasks = []
        self.refresh_list()

    def refresh_list(self):
        self.task_listbox.delete(0, tk.END)

        for i in range(len(self.tasks)):
            task = self.tasks[i]

            if task["completed"]:
                self.task_listbox.insert(tk.END, "[x] " + task["title"])
                self.task_listbox.itemconfig(i, fg="gray")
            else:
                self.task_listbox.insert(tk.END, "[ ] " + task["title"])

def main():
    app = TodoApp()
    app.mainloop()

if __name__ == "__main__":
    main()