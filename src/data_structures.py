"""Common data structures: Stack, Queue, LinkedList."""

from typing import Any, Iterator, List, Optional


class Stack:
    """LIFO stack backed by a Python list."""

    def __init__(self) -> None:
        self._items: List[Any] = []

    def push(self, item: Any) -> None:
        self._items.append(item)

    def pop(self) -> Any:
        if self.is_empty():
            raise IndexError("Pop from an empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        if self.is_empty():
            raise IndexError("Peek on an empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def size(self) -> int:
        return len(self._items)

    def __repr__(self) -> str:
        return f"Stack({self._items})"


class Queue:
    """FIFO queue backed by a Python list."""

    def __init__(self) -> None:
        self._items: List[Any] = []

    def enqueue(self, item: Any) -> None:
        self._items.append(item)

    def dequeue(self) -> Any:
        if self.is_empty():
            raise IndexError("Dequeue from an empty queue")
        return self._items.pop(0)

    def front(self) -> Any:
        if self.is_empty():
            raise IndexError("Front on an empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def size(self) -> int:
        return len(self._items)

    def __repr__(self) -> str:
        return f"Queue({self._items})"


class _Node:
    """Internal node for LinkedList."""

    def __init__(self, data: Any, next_node: Optional["_Node"] = None) -> None:
        self.data = data
        self.next = next_node


class LinkedList:
    """Singly linked list with common operations."""

    def __init__(self) -> None:
        self._head: Optional[_Node] = None
        self._size: int = 0

    def prepend(self, data: Any) -> None:
        self._head = _Node(data, self._head)
        self._size += 1

    def append(self, data: Any) -> None:
        new_node = _Node(data)
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def remove(self, data: Any) -> bool:
        if self._head is None:
            return False
        if self._head.data == data:
            self._head = self._head.next
            self._size -= 1
            return True
        current = self._head
        while current.next is not None:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def find(self, data: Any) -> bool:
        current = self._head
        while current is not None:
            if current.data == data:
                return True
            current = current.next
        return False

    def to_list(self) -> List[Any]:
        result = []
        current = self._head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def reverse(self) -> None:
        prev = None
        current = self._head
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self._head = prev

    def is_empty(self) -> bool:
        return self._head is None

    def size(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[Any]:
        current = self._head
        while current is not None:
            yield current.data
            current = current.next

    def __repr__(self) -> str:
        return f"LinkedList({self.to_list()})"
