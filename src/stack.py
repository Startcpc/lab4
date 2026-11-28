class Stack:
    """стек"""

    def __init__(self):
        """создание пустого стека"""
        self.data = []

    def push(self, item):
        """добавление элемента"""
        self.data.append(item)

    def pop(self):
        """извлечение элемента"""
        if not self.data:
            raise IndexError("стек пуст")
        return self.data.pop()

    def peek(self):
        """просмотр верхнего элемента"""
        if not self.data:
            raise IndexError("стек пуст")
        return self.data[-1]

    def __len__(self):
        """количество элементов"""
        return len(self.data)

    def __bool__(self):
        """проверка непустого стека"""
        return bool(self.data)
