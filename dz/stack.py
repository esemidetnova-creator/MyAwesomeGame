class StackIterator:
    def __init__(self, items):
        self._items = items
        self._index = len(items) - 1

    def __iter__(self):
        return self

    def __next__(self):
        if self._index < 0:
            raise StopIteration

        value = self._items[self._index]
        self._index -= 1
        return value


class Stack:
    def __init__(self, iterable=()):
        self._items = list(iterable)

    def push(self, value):
        self._items.append(value)

    def pop(self):
        return self._items.pop()

    def peek(self):
        return self._items[-1]

    def __len__(self):
        return len(self._items)

    def __bool__(self):
        return bool(self._items)

    def __contains__(self, value):
        return value in self._items

    def __repr__(self):
        return f"Stack({self._items!r})"

    def __iter__(self):
        return StackIterator(self._items)
