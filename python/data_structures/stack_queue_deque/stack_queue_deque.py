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


def check(title, result, expected):
    status = "OK" if result == expected else "ERROR"
    print(f"{title}: {result} | expected: {expected} | {status}")


def main():
    print("=== Stack ===")

    s1 = Stack()

    for value in [1, 2, 3]:
        s1.put(value)

    check("Stack all_elem", s1.all_elem(), [3, 2, 1])
    check("Stack get", [s1.get() for _ in range(4)], [3, 2, 1, None])
    check("Stack after get", s1.all_elem(), [])

    print("\n=== Queue ===")

    q1 = Queue()

    for value in [4, 5, 6]:
        q1.put(value)

    check("Queue all_elem", q1.all_elem(), [4, 5, 6])
    check("Queue get", [q1.get() for _ in range(4)], [4, 5, 6, None])
    check("Queue after get", q1.all_elem(), [])

    print("\n=== Deque: put to start, get from start ===")

    d1 = Deque()

    for value in [1, 2, 3]:
        d1.put(value, 0)

    check("Deque all_elem", d1.all_elem(), [3, 2, 1])
    check("Deque get from start", [d1.get(0) for _ in range(4)], [3, 2, 1, None])
    check("Deque after get", d1.all_elem(), [])

    print("\n=== Deque: put to end, get from end ===")

    d2 = Deque()

    for value in [1, 2, 3]:
        d2.put(value, 1)

    check("Deque all_elem", d2.all_elem(), [1, 2, 3])
    check("Deque get from end", [d2.get(1) for _ in range(4)], [3, 2, 1, None])
    check("Deque after get", d2.all_elem(), [])

    print("\n=== Deque: mixed operations ===")

    d3 = Deque()

    d3.put(1, 1)  # end
    d3.put(2, 1)  # end
    d3.put(0, 0)  # start
    d3.put(3, 1)  # end

    check("Deque all_elem", d3.all_elem(), [0, 1, 2, 3])

    mixed_result = [
        d3.get(0),  # 0
        d3.get(1),  # 3
        d3.get(0),  # 1
        d3.get(1),  # 2
        d3.get(0),  # None
    ]

    check("Deque mixed get", mixed_result, [0, 3, 1, 2, None])
    check("Deque after mixed get", d3.all_elem(), [])


if __name__ == "__main__":
    main()
