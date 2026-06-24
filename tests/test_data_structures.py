"""Tests for src/data_structures.py."""

import pytest

from src.data_structures import LinkedList, Queue, Stack


class TestStack:
    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek(self):
        s = Stack()
        s.push(42)
        assert s.peek() == 42
        assert s.size() == 1

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty() is True
        s.push(1)
        assert s.is_empty() is False

    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push("a")
        s.push("b")
        assert s.size() == 2

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.pop()

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.peek()

    def test_repr(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert repr(s) == "Stack([1, 2])"


class TestQueue:
    def test_enqueue_dequeue(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        assert q.dequeue() == "a"
        assert q.dequeue() == "b"

    def test_front(self):
        q = Queue()
        q.enqueue(10)
        assert q.front() == 10
        assert q.size() == 1

    def test_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        q.enqueue(1)
        assert q.is_empty() is False

    def test_size(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.size() == 3

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.dequeue()

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.front()

    def test_repr(self):
        q = Queue()
        q.enqueue(1)
        assert repr(q) == "Queue([1])"

    def test_fifo_order(self):
        q = Queue()
        for i in range(5):
            q.enqueue(i)
        for i in range(5):
            assert q.dequeue() == i


class TestLinkedList:
    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        assert ll.to_list() == [2, 1]

    def test_remove_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.remove(1) is True
        assert ll.to_list() == [2]

    def test_remove_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.remove(2) is True
        assert ll.to_list() == [1, 3]

    def test_remove_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.remove(2) is True
        assert ll.to_list() == [1]

    def test_remove_last_of_many(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.append(4)
        assert ll.remove(4) is True
        assert ll.to_list() == [1, 2, 3]

    def test_remove_not_found(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.remove(99) is False

    def test_remove_from_empty(self):
        ll = LinkedList()
        assert ll.remove(1) is False

    def test_find(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.find(2) is True
        assert ll.find(99) is False

    def test_reverse(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.reverse()
        assert ll.to_list() == [3, 2, 1]

    def test_reverse_empty(self):
        ll = LinkedList()
        ll.reverse()
        assert ll.to_list() == []

    def test_is_empty(self):
        ll = LinkedList()
        assert ll.is_empty() is True
        ll.append(1)
        assert ll.is_empty() is False

    def test_size(self):
        ll = LinkedList()
        assert ll.size() == 0
        ll.append(1)
        ll.append(2)
        assert ll.size() == 2
        ll.remove(1)
        assert ll.size() == 1

    def test_iter(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert list(ll) == [1, 2, 3]

    def test_repr(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert repr(ll) == "LinkedList([1, 2])"
