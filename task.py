import time
from typing import Any, Optional
from exceptions import InvalidTaskIdError, InvalidPriorityError, InvalidStatusError

class ValidatedId:
    """descriptor для id задачи (data)"""
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name, None)

    def __set__(self, obj, value):
        if not isinstance(value, (int, str)):
            raise InvalidTaskIdError("id должен быть int или str")
        if isinstance(value, int) and value <= 0:
            raise InvalidTaskIdError("id как int должен быть > 0")
        if isinstance(value, str) and len(value.strip()) == 0:
            raise InvalidTaskIdError("id как str не может быть пустым")
        setattr(obj, self.private_name, value)
    def __delete__(self, obj):
        raise InvalidTaskIdError("нельзя удалить id задачи")

class ValidatedPriority:
    """descriptor для приоритета (data)"""
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name, 5)
    def __set__(self, obj, value):
        if not isinstance(value, int):
            raise InvalidPriorityError("приоритет должен быть int")
        if not (1 <= value <= 10):
            raise InvalidPriorityError("приоритет должен быть от 1 до 10")
        setattr(obj, self.private_name, value)
    def __delete__(self, obj):
        raise InvalidPriorityError("нельзя удалять приоритет")

class ValidatedStatus:
    """descriptor для статуса (data)"""
    statuses = {"pending", "in_progress", "completed", "failed"}
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name, "pending")
    def __set__(self, obj, value):
        if value not in self.statuses:
            raise InvalidStatusError(f"недопустимый статус: {value}. Допустимые: {self.statuses}")
        setattr(obj, self.private_name, value)
    def __delete__(self, obj):
        raise InvalidStatusError("нельзя удалять статус")


class NonDataDescription:
    """Non-data дескриптор"""
    def __get__(self, obj, objtype=None):
        return "это пример non-data дескриптора"

class Task:
    """
    data дескрипторы: id, priority, status
    property: created_at, is_ready, description
    """
    id = ValidatedId()
    priority = ValidatedPriority()
    status = ValidatedStatus()
    def __init__(self, task_id: Any, description: str, priority: int = 5, status: str = "pending"):
        self.id = task_id
        self.description = description
        self.priority = priority
        self.status = status
        self._created_at = time.time()
    @property
    def created_at(self) -> float:
        """Время создания"""
        return self._created_at
    @property
    def is_ready(self) -> bool:
        """Готова ли задача к выполнению"""
        return self.status == "pending"
    @property
    def description(self) -> str:
        return self._description
    @description.setter
    def description(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError("описание должно быть строкой")
        if len(value.strip()) == 0:
            raise ValueError("описание не может быть пустым")
        self._description = value.strip()

    def start(self) -> None:
        """Начать выполнение задачи"""
        if self.status not in ("pending", "failed"):
            raise InvalidStatusError(f"нельзя начать задачу со статусом '{self.status}'")
        self.status = "in_progress"

    def complete(self) -> None:
        """Завершить задачу"""
        if self.status != "in_progress":
            raise InvalidStatusError(f"нельзя завершить задачу со статусом '{self.status}'")
        self.status = "completed"
    def fail(self, reason: str = "") -> None:
        """Пометить задачу как проваленную"""
        self.status = "failed"
        if reason:
            self._failure_reason = reason

    @property
    def failure_reason(self) -> Optional[str]:
        """Причина провала"""
        return getattr(self, "_failure_reason", None)
    def __repr__(self) -> str:
        return (f"Task(id={self.id!r}, description={self.description!r}, priority={self.priority}, status={self.status})")