class Singly_Node:
    def __init__(self, data=None, next_node=None):
        self._data = data
        self._next = next_node


class Doubly_Node:
    def __init__(self, data=None, prev=None, next_node=None):
        self._data = data
        self._prev = prev
        self._next = next_node


class Stack:
    def __init__(self):
        self._head = None

    def put(self, data):
        self._head = Singly_Node(data, self._head)

    def get(self):
        if self._head is None:
            return None

        data = self._head._data
        self._head = self._head._next
        return data

    def all_elem(self):
        result = []
        elem = self._head
        while elem is not None:
            result.append(elem._data)
            elem = elem._next
        return result


class Queue:
    def __init__(self):
        self._head = None

    def put(self, data):
        if self._head is None:
            self._head = Singly_Node(data)
        else:
            last = self._head
            while last._next is not None:
                last = last._next
            last._next = Singly_Node(data)

    def get(self):
        if self._head is None:
            return None

        data = self._head._data
        self._head = self._head._next
        return data

    def all_elem(self):
        result = []
        elem = self._head
        while elem is not None:
            result.append(elem._data)
            elem = elem._next
        return result


class Deque:
    def __init__(self):
        self._head = None
        self._tail = None

    def put(self, data, key):
        new_node = Doubly_Node(data)

        if key == 0:
            if self._head is None:
                self._head = new_node
                self._tail = new_node
            else:
                new_node._next = self._head
                self._head._prev = new_node
                self._head = new_node

        elif key == 1:
            if self._tail is None:
                self._head = new_node
                self._tail = new_node
            else:
                new_node._prev = self._tail
                self._tail._next = new_node
                self._tail = new_node

    def get(self, key):
        if key == 0:
            if self._head is None:
                return None

            data = self._head._data
            self._head = self._head._next
            if self._head is None:
                self._tail = None
            else:
                self._head._prev = None
            return data

        if key == 1:
            if self._tail is None:
                return None

            data = self._tail._data
            self._tail = self._tail._prev
            if self._tail is None:
                self._head = None
            else:
                self._tail._next = None
            return data

        return None

    def all_elem(self):
        result = []
        elem = self._head
        while elem is not None:
            result.append(elem._data)
            elem = elem._next
        return result
