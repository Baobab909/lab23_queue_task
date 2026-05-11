from task import Task
from task_queue import TaskQueue
def main():
    print("Лабораторная работа №3: Очередь задач (TaskQueue)")
    print("\n1. Создаём задачи для тестирования:")
    tasks = [
        Task(task_id=1, description="Отправить email клиенту", priority=5, status="pending"),
        Task(task_id=2, description="Обновить базу данных", priority=8, status="in_progress"),
        Task(task_id=3, description="Сгенерировать отчёт", priority=3, status="completed"),
        Task(task_id=4, description="Проверить серверы", priority=10, status="pending"),
        Task(task_id=5, description="Обработать платёж", priority=7, status="failed"),
        Task(task_id=6, description="Загрузить файлы на сервер", priority=9, status="pending"),
        Task(task_id=7, description="Сделать бэкап", priority=4, status="pending"),
        Task(task_id=8, description="Отправить уведомления", priority=6, status="completed")]
    for task in tasks:
        print(f"{task}")
    print("-" * 20)
    print("\n2. Создаём очередь и добавляем задачи:")
    queue = TaskQueue(tasks)
    print(f"Создана очередь: {queue}")
    print(f"Количество задач: {len(queue)}")
    new_task = Task(task_id=9, description="Новая задача после создания", priority=8, status="pending")
    queue.add(new_task)
    print(f"Добавили ещё одну задачу: {new_task}")
    print(f"Теперь в очереди: {len(queue)} задач")
    print("-" * 20)
    print("\n3. Перебираем задачи через for:")
    for task in queue:
        print(f"Задача {task.id}: {task.description[:30]:<30}[статус: {task.status}, приоритет: {task.priority}]")
    print("-" * 20)
    print("\n4. Перебираем задачи ещё раз (проверяем, что повторный обход работает):")
    count = 0
    for task in queue:
        count += 1
    print(f"При повторном обходе получили {count} задач (должно быть {len(queue)})")
    print("-" * 20)
    print("\n5. Проверяем совместимость со встроенными функциями:")
    print(f"len(queue) = {len(queue)}")
    print(f"list(queue) даёт {len(list(queue))} элементов")
    print(f"Первая задача в очереди: queue[0] = {queue[0].description}")
    print("-" * 20)
    print("\n6. Ленивая фильтрация")
    pending_tasks = queue.filter_by_status("pending")
    print("Задачи, которые ждут выполнения:")
    for task in pending_tasks:
        print(f" Задача {task.id}: {task.description} (приоритет {task.priority})")
    high_priority = queue.filter_by_priority(8)
    print("Задачи с высоким приоритетом:")
    for task in high_priority:
        print(f"  Задача {task.id}: {task.description} (приоритет {task.priority})")
    medium_priority = queue.filter_by_priority_range(4, 6)
    print("Задачи со средним приоритетом:")
    for task in medium_priority:
        print(f" Задача {task.id}: {task.description} (приоритет {task.priority})")
    print("-" * 20)
    print("\n7.Комбинированные фильтры")
    urgent = queue.get_urgent_tasks()
    urgent_list = list(urgent)
    if urgent_list:
        for task in urgent_list:
            print(f"  Задача {task.id}: {task.description} (приоритет {task.priority})")
    else:
        print("  Нет срочных задач")
    even_id_tasks = queue.filter(lambda t: t.id % 2 == 0)
    print("Задачи с чётным id:")
    for task in even_id_tasks:
        print(f" Задача {task.id}: {task.description}")
    recent_tasks = queue.filter(lambda t: t.created_at > 0)
    print(f"Задач, созданных когда-либо: {len(list(recent_tasks))}")
    print("-" * 20)
    print("\n8. Вспомогательные фильтры:")
    print(f"Готовых задач (filter_ready): {len(list(queue.filter_ready()))}")
    print(f"Выполненных задач (filter_completed): {len(list(queue.filter_completed()))}")
    print(f"Проваленных задач (filter_failed): {len(list(queue.filter_failed()))}")
    print(f"В процессе (filter_in_progress): {len(list(queue.filter_in_progress()))}")
    print("-" * 20)
    print("\n9. Демонстрация ленивости (генераторы не загружают всё в память):")
    filtered = queue.filter_by_status("pending")
    print(f"Тип результата filter_by_status: {type(filtered).__name__}")
    print("Берём первые 3 готовые задачи:")
    count = 0
    for task in queue.filter_ready():
        print(f"  {task.description}")
        count += 1
        if count >= 3:
            break
if __name__ == "__main__":
    main()