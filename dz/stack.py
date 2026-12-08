class StackIterator:
    def __init__(self, items):
        self._items = items #запоминаем список стека
        self._index = len(items) - 1 #указатель на последний элемент

    def __iter__(self):
        return self # Возвращаем тот же итератор с его текущей позицией

    def __next__(self):
        if self._index < 0: # Если прошли все элементы
            raise StopIteration # Сообщаем, что обход закончен

        value = self._items[self._index] # Запоминаем число на текущей позиции
        self._index -= 1 # Сдвигаем указатель влево для следующего вызова
        return value # Отдаём число, которое запомнили до сдвига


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
