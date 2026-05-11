from typing import Iterator, List, Optional, Callable
from task import Task

class TaskQueueIterator:
    """итератор для очереди задач"""
    def __init__(self, tasks: List[Task]):
        self._tasks = tasks
        self._index = 0
    def __iter__(self):
        return self
    def __next__(self) -> Task:
        if self._index >= len(self._tasks):
            raise StopIteration
        task = self._tasks[self._index]
        self._index += 1
        return task

class TaskQueue:
    """очередь задач"""
    def __init__(self, tasks: Optional[List[Task]] = None):
        if tasks:
            self._tasks:List[Task] = tasks.copy()
        else:
            self._tasks: List[Task] = []
    def add(self, task: Task) -> None:
        """добавляет одну задачу в очередь"""
        self._tasks.append(task)
    def add_all(self, tasks: List[Task]) -> None:
        """Добавляет сразу весь список в очередь"""
        self._tasks.extend(tasks)
    def __len__(self) -> int:
        """возвращает количество задач"""
        return len(self._tasks)
    def __getitem__(self, index: int) -> Task:
        """чтобы обращаться к задачам по индексу"""
        return self._tasks[index]
    def __iter__(self) -> Iterator[Task]:
        """создаёт новый итератор для обхода очереди"""
        return TaskQueueIterator(self._tasks)


    def filter_by_status(self, status: str) -> Iterator[Task]:
        """оставляет только задачи с нужным статусом"""
        for task in self._tasks:
            if task.status == status:
                yield task
    def filter_by_priority(self, min_priority: int, max_priority: Optional[int] = None) -> Iterator[Task]:
        """оставляет задачи с приоритетом >= min_priority"""
        for task in self._tasks:
            if task.priority >= min_priority:
                if max_priority is None or task.priority <= max_priority:
                    yield task

    def filter(self, predicate: Callable[[Task], bool]) -> Iterator[Task]:
        """Универсальный фильтр"""
        for task in self._tasks:
            if predicate(task):
                yield task
    def filter_ready(self) -> Iterator[Task]:
        return self.filter_by_status("pending")
    def filter_completed(self) -> Iterator[Task]:
        return self.filter_by_status("completed")
    def filter_failed(self) -> Iterator[Task]:
        return self.filter_by_status("failed")
    def filter_in_progress(self) -> Iterator[Task]:
        return self.filter_by_status("in_progress")
    def filter_by_priority_range(self, min_priority: int, max_priority: int) -> Iterator[Task]:
        return self.filter(lambda t: min_priority <= t.priority <= max_priority)

    def get_urgent_tasks(self) -> Iterator[Task]:
        """возвращает срочные задачи(статус "pending", приоритет >= 8)"""
        for task in self._tasks:
            if task.status == "pending" and task.priority >= 8:
                yield task

    def get_pending_high_priority(self, threshold: int = 7) -> Iterator[Task]:
        """возвращает задачи, которые ждут выполнения и имеют высокий приоритет"""
        for task in self._tasks:
            if task.status == "pending" and task.priority >= threshold:
                yield task

    def __repr__(self) -> str:
        return f"TaskQueue(tasks={len(self._tasks)} items)"
    def get_all_tasks(self) -> List[Task]:
        return self._tasks.copy()