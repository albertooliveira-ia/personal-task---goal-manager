class TaskManager:
    def __init__(self):
        # Empezamos con unas tareas de ejemplo
        self.tasks = [
            {"id": 1, "task": "Finish Python project", "status": "In Progress"},
            {"id": 2, "task": "Learn Flask Routes", "status": "Pending"}
        ]

    def get_all(self):
        return self.tasks

    def add_task(self, name):
        new_id = len(self.tasks) + 1
        self.tasks.append({"id": new_id, "task": name, "status": "Pending"})