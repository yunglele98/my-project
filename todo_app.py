"""A simple in-memory todo list application."""

from datetime import datetime


class TodoItem:
    def __init__(self, title: str):
        self.title = title
        self.completed = False
        self.created_at = datetime.now()

    def __repr__(self):
        status = "x" if self.completed else " "
        return f"[{status}] {self.title}"


class TodoList:
    def __init__(self):
        self.items: list[TodoItem] = []

    def add(self, title: str) -> TodoItem:
        item = TodoItem(title)
        self.items.append(item)
        return item

    def complete(self, index: int) -> None:
        self.items[index].completed = True

    def remove(self, index: int) -> None:
        self.items.pop(index)

    def pending(self) -> list[TodoItem]:
        return [item for item in self.items if not item.completed]

    def summary(self) -> str:
        total = len(self.items)
        done = sum(1 for item in self.items if item.completed)
        return f"{done}/{total} tasks completed"
