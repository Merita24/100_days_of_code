from models.tasks import Tasks

class TaskManager:
    def __init__(self):
        self._tasks=[]
        self._task_next_id=1


    def add_task(self,task_name,task_description):
        task=Tasks(self._task_next_id,task_name,task_description,False)
        self._tasks.append(task)
        self._task_next_id+=1
        return task

    def get_all_tasks(self):
        return self._tasks.copy()

    def get_task_by_id(self,task_id):
        for task in self._tasks:
            if task.task_id==task_id:
                return task

        raise ValueError(f"Task with ID {task_id} not found.")


    def complete_task(self,task_id):
        task=self.get_task_by_id(task_id)
        if task.is_completed:
            raise ValueError(f"Task with ID {task_id} is already completed.")
        task.mark_as_completed()

    def delete_task(self,task_id):
        task=self.get_task_by_id(task_id)
        self._tasks.remove(task)

    def get_completed_tasks(self):
        return [task for task in self._tasks if task.is_completed]

    def get_pending_tasks(self):
        return [task for task in self._tasks if not task.is_completed]

