class Tasks:
    def __init__(self,task_id,task_name,task_description,is_completed=False):
        if task_id <=0:
            raise ValueError("Task ID must be a positive integer.")
        if not task_name.strip():
            raise ValueError("Task name cannot be empty.")
        if not task_description.strip():
            raise ValueError("Task description cannot be empty.")
        if not isinstance(is_completed, bool):
            raise ValueError("is_completed must be a boolean value.")

        self._task_id = task_id
        self._task_name = task_name
        self._task_description = task_description
        self._is_completed = is_completed



    @property
    def task_id(self):
        return self._task_id

    @property
    def task_name(self):
        return self._task_name

    @property
    def task_description(self):
        return self._task_description

    @property
    def is_completed(self):
        return self._is_completed


    def mark_as_completed(self):
        self._is_completed = True

    def __str__(self):
        return f"Task ID : {self._task_id} | task name: {self._task_name} | task description: {self._task_description} | is completed: {self._is_completed}"


