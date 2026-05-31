from src.structures import Deque, Queue, Stack


def make_stack(values):
    stack = Stack()
    for value in values:
        stack.put(value)
    return stack


def make_queue(values):
    queue = Queue()
    for value in values:
        queue.put(value)
    return queue


def make_deque(values, key):
    deque = Deque()
    for value in values:
        deque.put(value, key)
    return deque


# Stack


def test_stack_put_adds_elements_to_top():
    stack = make_stack([1, 2, 3])

    assert stack.all_elem() == [3, 2, 1]


def test_stack_get_returns_elements_in_lifo_order():
    stack = make_stack([1, 2, 3])

    assert stack.get() == 3
    assert stack.get() == 2
    assert stack.get() == 1


def test_stack_get_from_empty_stack_returns_none():
    stack = Stack()

    assert stack.get() is None


def test_stack_is_empty_after_all_elements_are_removed():
    stack = make_stack([1, 2, 3])

    stack.get()
    stack.get()
    stack.get()

    assert stack.all_elem() == []


# Queue


def test_queue_put_keeps_elements_in_input_order():
    queue = make_queue([4, 5, 6])

    assert queue.all_elem() == [4, 5, 6]


def test_queue_get_returns_elements_in_fifo_order():
    queue = make_queue([4, 5, 6])

    assert queue.get() == 4
    assert queue.get() == 5
    assert queue.get() == 6


def test_queue_get_from_empty_queue_returns_none():
    queue = Queue()

    assert queue.get() is None


def test_queue_is_empty_after_all_elements_are_removed():
    queue = make_queue([4, 5, 6])

    queue.get()
    queue.get()
    queue.get()

    assert queue.all_elem() == []


# Deque


def test_deque_put_to_start_adds_elements_to_beginning():
    deque = make_deque([1, 2, 3], 0)

    assert deque.all_elem() == [3, 2, 1]


def test_deque_get_from_start_returns_first_elements():
    deque = make_deque([1, 2, 3], 0)

    assert deque.get(0) == 3
    assert deque.get(0) == 2
    assert deque.get(0) == 1


def test_deque_put_to_end_adds_elements_to_end():
    deque = make_deque([1, 2, 3], 1)

    assert deque.all_elem() == [1, 2, 3]


def test_deque_get_from_end_returns_last_elements():
    deque = make_deque([1, 2, 3], 1)

    assert deque.get(1) == 3
    assert deque.get(1) == 2
    assert deque.get(1) == 1


def test_deque_get_from_empty_deque_returns_none():
    deque = Deque()

    assert deque.get(0) is None
    assert deque.get(1) is None


def test_deque_is_empty_after_removing_from_start():
    deque = make_deque([1, 2, 3], 0)

    deque.get(0)
    deque.get(0)
    deque.get(0)

    assert deque.all_elem() == []


def test_deque_is_empty_after_removing_from_end():
    deque = make_deque([1, 2, 3], 1)

    deque.get(1)
    deque.get(1)
    deque.get(1)

    assert deque.all_elem() == []


def test_deque_mixed_put_operations_create_correct_order():
    deque = Deque()

    deque.put(1, 1)
    deque.put(2, 1)
    deque.put(0, 0)
    deque.put(3, 1)

    assert deque.all_elem() == [0, 1, 2, 3]


def test_deque_mixed_get_operations_return_correct_order():
    deque = Deque()

    deque.put(1, 1)
    deque.put(2, 1)
    deque.put(0, 0)
    deque.put(3, 1)

    assert deque.get(0) == 0
    assert deque.get(1) == 3
    assert deque.get(0) == 1
    assert deque.get(1) == 2
    assert deque.get(0) is None


def test_deque_get_with_invalid_key_returns_none():
    deque = make_deque([1, 2, 3], 1)

    assert deque.get(2) is None
