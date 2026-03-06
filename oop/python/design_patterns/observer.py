"""
Observer Pattern

Defines a one-to-many dependency between objects so that when one object
changes state, all its dependents are notified and updated automatically.

Use cases:
    - Event systems
    - UI update notifications
    - Pub/sub messaging
"""

from abc import ABC, abstractmethod


class Observer(ABC):
    @abstractmethod
    def update(self, event: str, data: any) -> None: ...


class EventManager:
    def __init__(self):
        self._listeners: dict[str, list[Observer]] = {}

    def subscribe(self, event: str, listener: Observer):
        self._listeners.setdefault(event, []).append(listener)

    def unsubscribe(self, event: str, listener: Observer):
        self._listeners.get(event, []).remove(listener)

    def notify(self, event: str, data: any = None):
        for listener in self._listeners.get(event, []):
            listener.update(event, data)


class Store:
    def __init__(self):
        self.events = EventManager()
        self._inventory: dict[str, int] = {}

    def add_item(self, item: str, qty: int):
        self._inventory[item] = self._inventory.get(item, 0) + qty
        self.events.notify("item_added", {"item": item, "qty": qty})

    def remove_item(self, item: str, qty: int):
        if self._inventory.get(item, 0) >= qty:
            self._inventory[item] -= qty
            self.events.notify("item_removed", {"item": item, "qty": qty})


class EmailAlert(Observer):
    def update(self, event: str, data: any) -> None:
        print(f"[Email] Event '{event}': {data}")


class LogObserver(Observer):
    def update(self, event: str, data: any) -> None:
        print(f"[Log] {event} -> {data}")


if __name__ == "__main__":
    store = Store()
    store.events.subscribe("item_added", EmailAlert())
    store.events.subscribe("item_added", LogObserver())
    store.events.subscribe("item_removed", LogObserver())

    store.add_item("Widget", 10)
    store.remove_item("Widget", 3)
