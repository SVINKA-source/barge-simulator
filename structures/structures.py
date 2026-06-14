class Node:

    def __init__(self, value):
        self.value = value
        self.next = None


class Stack:
    def __init__(self):
        self._top = None
        self._size = 0

    def push(self, value):
        new_node = Node(value)
        new_node.next = self._top
        self._top = new_node
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Стек пуст")
        pop_node = self._top
        self._top = self._top.next
        self._size -= 1
        return pop_node.value

    def peek(self):
        if self.is_empty():
            raise IndexError("Стек пуст")
        return self._top.value

    def is_empty(self):
        return self._top is None

    def __len__(self):
        return self._size