class TaskError(Exception):
    """Базовая обработка ошибок"""
    pass
class InvalidTaskIdError(TaskError):
    """Некорректный идентификатор задачи"""
    pass
class InvalidPriorityError(TaskError):
    """Некорректный приоритет задачи"""
    pass
class InvalidStatusError(TaskError):
    """Некорректный статус задачи"""
    pass