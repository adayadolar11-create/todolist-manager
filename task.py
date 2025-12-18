import os

class Task:
    def __init__(self, description, deadline="", category="Personal", notes=""):
        self.description = description
        self.is_completed = False
        self.deadline = deadline
        self.category = category
        self.notes = notes

    def mark_as_complete(self):
        self.is_completed = True

    def display_task(self, index):
        status = "[✓]" if self.is_completed else "[  ]" 
        cat_info = f"[{self.category}]" if self.category else ""
        date_info = f" | 📅 {self.deadline}" if self.deadline else ""
        return f"{status} {self.description} {cat_info}{date_info}"

class TaskManager:
    def __init__(self, filename):
        self.tasks = []
        self.filename = filename
        self.load_tasks()

    def add_task(self, description):
        if description:
            task = Task(description)
            self.tasks.append(task)
            print(f"Task '{description}' added.")

    def complete_task(self, index):
        if 0 < index <= len(self.tasks):
            self.tasks[index - 1].mark_as_complete()

    def delete_task(self, index):
        if 0 < index <= len(self.tasks):
            self.tasks.pop(index - 1)

    # --- SAVE ---
    def save_tasks(self):
        try:
            with open(self.filename, 'w', encoding='utf-8') as file:
                for task in self.tasks:
                    clean_notes = task.notes.replace('\n', ' ') 
                    line = f"{task.description}|{task.is_completed}|{task.deadline}|{task.category}|{clean_notes}\n"
                    file.write(line)
            print("Data berhasil disimpan lengkap!")
        except IOError as e:
            print(f"Gagal simpan: {e}")
    # --- LOAD ---
    def load_tasks(self):
        if not os.path.exists(self.filename):
            return
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                for line in file:
                    parts = line.strip().split('|') 
                    
                    if len(parts) >= 2:
                        description = parts[0]
                        is_completed = parts[1] == 'True'
                        
                        # Ambil data tambahan (jika ada di file)
                        deadline = parts[2] if len(parts) > 2 else ""
                        category = parts[3] if len(parts) > 3 else "Personal"
                        notes = parts[4] if len(parts) > 4 else ""

                        task = Task(description, deadline, category, notes)
                        task.is_completed = is_completed
                        self.tasks.append(task)
        except Exception as e:
            print(f"Error loading: {e}")