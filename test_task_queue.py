import pytest
from task import Task
from task_queue import TaskQueue, TaskQueueIterator
class TestTaskQueue:
    def setup_method(self):
        self.task1 = Task(task_id=1, description="Задача 1", priority=5, status="pending")
        self.task2 = Task(task_id=2, description="Задача 2", priority=8, status="in_progress")
        self.task3 = Task(task_id=3, description="Задача 3", priority=3, status="completed")
        self.task4 = Task(task_id=4, description="Задача 4", priority=10, status="pending")
        self.task5 = Task(task_id=5, description="Задача 5", priority=2, status="failed")
        self.task6 = Task(task_id=6, description="Задача 6", priority=9, status="pending")
        self.all_tasks = [self.task1, self.task2, self.task3, self.task4, self.task5, self.task6]
        self.queue = TaskQueue(self.all_tasks)
    def test_len(self):
        assert len(self.queue) == 6
        empty_queue = TaskQueue()
        assert len(empty_queue) == 0
    def test_add_task(self):
        new_task = Task(task_id=7, description="Новая задача")
        self.queue.add(new_task)
        assert len(self.queue) == 7
        assert self.queue[6].id == 7
    def test_add_all(self):
        new_tasks = [Task(task_id=7, description="Задача 7"),Task(task_id=8, description="Задача 8")]
        self.queue.add_all(new_tasks)
        assert len(self.queue) == 8
        assert self.queue[6].id == 7
        assert self.queue[7].id == 8
    def test_getitem(self):
        assert self.queue[0].id == 1
        assert self.queue[2].id == 3
        assert self.queue[5].id == 6
    def test_getitem_error(self):
        with pytest.raises(IndexError):
            task = self.queue[100]
    def test_iteration(self):
        tasks = list(self.queue)
        assert len(tasks) == 6
        assert tasks[0].id == 1
        assert tasks[-1].id == 6
    def test_repeat_iteration(self):
        first = [task.id for task in self.queue]
        second = [task.id for task in self.queue]
        assert first == second
    def test_for_loop(self):
        count = 0
        for _ in self.queue:
            count += 1
        assert count == 6
    def test_empty_queue_iteration(self):
        empty = TaskQueue()
        count = 0
        for _ in empty:
            count += 1
        assert count == 0
    def test_iterator_next(self):
        it = TaskQueueIterator(self.all_tasks)
        assert next(it).id == 1
        assert next(it).id == 2
        assert next(it).id == 3
    def test_iterator_stop(self):
        it = TaskQueueIterator(self.all_tasks)
        for _ in range(6):
            next(it)
        with pytest.raises(StopIteration):
            next(it)
    def test_filter_by_status_pending(self):
        pending = list(self.queue.filter_by_status("pending"))
        assert len(pending) == 3
        for task in pending:
            assert task.status == "pending"
    def test_filter_by_status_completed(self):
        completed = list(self.queue.filter_by_status("completed"))
        assert len(completed) == 1
        assert completed[0].status == "completed"
    def test_filter_by_status_failed(self):
        failed = list(self.queue.filter_by_status("failed"))
        assert len(failed) == 1
        assert failed[0].status == "failed"
    def test_filter_by_priority_min(self):
        high = list(self.queue.filter_by_priority(8))
        assert len(high) == 3
        for task in high:
            assert task.priority >= 8
    def test_filter_by_priority_range(self):
        medium = list(self.queue.filter_by_priority(4, 6))
        assert len(medium) == 1
        assert medium[0].priority == 5
    def test_filter_by_priority_high(self):
        result = list(self.queue.filter_by_priority(100))
        assert result == []
    def test_universal_filter(self):
        even_ids = list(self.queue.filter(lambda t: t.id % 2 == 0))
        assert len(even_ids) == 3
        for task in even_ids:
            assert task.id % 2 == 0
    def test_filter_ready(self):
        ready = list(self.queue.filter_ready())
        assert len(ready) == 3
        for task in ready:
            assert task.status == "pending"
    def test_filter_completed(self):
        completed = list(self.queue.filter_completed())
        assert len(completed) == 1
    def test_filter_failed(self):
        failed = list(self.queue.filter_failed())
        assert len(failed) == 1
    def test_filter_in_progress(self):
        progress = list(self.queue.filter_in_progress())
        assert len(progress) == 1
        assert progress[0].status == "in_progress"
    def test_filter_by_priority_range_method(self):
        result = list(self.queue.filter_by_priority_range(5, 7))
        assert len(result) == 1
        assert result[0].priority == 5
    def test_get_urgent_tasks(self):
        urgent = list(self.queue.get_urgent_tasks())
        assert len(urgent) == 2  # задача 4 (10) и задача 6 (9)
        for task in urgent:
            assert task.status == "pending"
            assert task.priority >= 8
    def test_get_pending_high_priority(self):
        result = list(self.queue.get_pending_high_priority())
        assert len(result) == 2
    def test_get_pending_high_priority_threshold(self):
        result = list(self.queue.get_pending_high_priority(threshold=10))
        assert len(result) == 1
        assert result[0].id == 4
    def test_repr(self):
        assert "TaskQueue" in repr(self.queue)
        assert "6 items" in repr(self.queue)
    def test_get_all_tasks(self):
        all_tasks = self.queue.get_all_tasks()
        assert len(all_tasks) == 6
        all_tasks.pop()
        assert len(self.queue) == 6
    def test_lazy_filter_returns_generator(self):
        result = self.queue.filter_by_status("pending")
        assert not isinstance(result, list)
        assert hasattr(result, '__iter__')
        assert hasattr(result, '__next__')
    def test_can_stop_filter_early(self):
        filtered = self.queue.filter_by_priority(8)
        count = 0
        for _ in filtered:
            count += 1
            if count == 2:
                break
        assert count == 2
    def test_queue_with_one_task(self):
        task = Task(task_id=99, description="Одна задача")
        queue = TaskQueue([task])
        assert len(queue) == 1
        assert list(queue)[0].id == 99


class TestTaskQueueEmpty:
    def setup_method(self):
        self.empty_queue = TaskQueue()
    def test_len_zero(self):
        assert len(self.empty_queue) == 0
    def test_add_to_empty(self):
        task = Task(task_id=1, description="Первая")
        self.empty_queue.add(task)
        assert len(self.empty_queue) == 1
        assert self.empty_queue[0].id == 1
    def test_filter_empty(self):
        result = list(self.empty_queue.filter_by_status("pending"))
        assert result == []

    def test_filter_priority_empty(self):
        result = list(self.empty_queue.filter_by_priority(5))
        assert result == []
    def test_urgent_empty(self):
        result = list(self.empty_queue.get_urgent_tasks())
        assert result == []
    def test_iterate_empty(self):
        count = 0
        for _ in self.empty_queue:
            count += 1
        assert count == 0


class TestTaskQueueEdgeCases:
    def test_create_without_args(self):
        queue = TaskQueue()
        assert len(queue) == 0
    def test_create_with_empty_list(self):
        queue = TaskQueue([])
        assert len(queue) == 0

    def test_same_id_different_tasks(self):
        task1 = Task(task_id=1, description="Описание 1")
        task2 = Task(task_id=1, description="Описание 2")
        queue = TaskQueue([task1, task2])
        assert len(queue) == 2
        assert queue[0] is not queue[1]
    def test_order_preserved(self):
        queue = TaskQueue()
        ids = [10, 20, 30, 40]
        for tid in ids:
            queue.add(Task(task_id=tid, description=f"task{tid}"))
        result = [task.id for task in queue]
        assert result == ids

    def test_filter_chaining(self):
        tasks = [
            Task(task_id=1, description="A", priority=9, status="pending"),
            Task(task_id=2, description="B", priority=5, status="pending"),
            Task(task_id=3, description="C", priority=8, status="completed"),
        ]
        queue = TaskQueue(tasks)
        ready = queue.filter_ready()
        urgent = [t for t in ready if t.priority >= 8]
        assert len(urgent) == 1
        assert urgent[0].id == 1
if __name__ == "__main__":
    pytest.main([__file__, "-v", "--cov=.", "--cov-report=term-missing"])