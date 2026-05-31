cache = {}


def memoize(func):
    def wrapper(*args, **kwargs):
        key = (tuple(sorted(args)), tuple(sorted(kwargs.items())))
        if key in cache:
            print("is cached")
            return cache[key]

        print("is not cached")
        result = func(*args, **kwargs)
        cache[key] = result
        return result

    return wrapper


@memoize
def my_sum(*args, **kwargs):
    return sum(args) + sum(kwargs.values())


def main():
    my_sum(1, 2, a=3, b=4)
    my_sum(2, 1, b=4, a=3)


if __name__ == "__main__":
    main()
