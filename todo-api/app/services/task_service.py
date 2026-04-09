class TaskService:
    def __init__(self):
        self.tasks = []

    def get_tasks(self):
        return self.tasks

    def create_task(self, task: dict):
        self.tasks.append(task)
        return {"message": "Task created", "task": task}
