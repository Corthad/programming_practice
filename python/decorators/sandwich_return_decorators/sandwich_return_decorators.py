def bread(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return "bread\n" + result + "bread\n"

    return wrapper


def salat(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return "salat\n" + result

    return wrapper


def tomato(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return "tomato\n" + result

    return wrapper


def meat(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return "meat\n" + result

    return wrapper


@bread
@meat
@tomato
@salat
def make_sandwich():
    return ""


def main():
    print(make_sandwich())


if __name__ == "__main__":
    main()
