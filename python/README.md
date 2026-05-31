
# Python Practice

Репозиторий с учебными практическими работами по Python.

Работы разложены по темам: базовый синтаксис, декораторы, ООП, структуры данных и тестирование.

## Структура

| Раздел | Работа | Что внутри |
|---|---|---|
| `basics/hello_world` | Hello World | Минимальная программа с функцией `main` |
| `decorators/sandwich_print_decorators` | Декораторы: вывод ингредиентов | Сборка «бутерброда» через цепочку декораторов с выводом в консоль |
| `decorators/sandwich_return_decorators` | Декораторы: возврат строки | Сборка результата через декораторы, которые возвращают строку |
| `decorators/memoization_decorator` | Мемоизация | Простой кэш результатов функции через декоратор |
| `oop/alchemy_elements` | Алхимик | Класс `Element` и перегрузка оператора `+` |
| `oop/rock_paper_scissors` | Камень, ножницы, бумага | Консольная игра с правилами и подсчётом очков |
| `data_structures/stack_queue_deque` | Стек, очередь, дек | Реализация структур данных на связанных узлах |
| `testing/pytest_stack_queue_deque` | Pytest для структур данных | Тесты для стека, очереди и дека |

## Запуск обычной работы

Перейдите в папку нужной работы и запустите файл Python:

```bash
python file_name.py
```

Например:

```bash
python basics/hello_world/hello_world.py
```

## Запуск тестов

```bash
cd testing/pytest_stack_queue_deque
pytest
```
