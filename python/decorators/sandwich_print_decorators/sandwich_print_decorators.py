def bread(func):
    def wrapper(*args, **kwargs):
        print("bread")
        result = func(*args, **kwargs)
        print("bread")
        return result

    return wrapper


def salat(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print("salat")
        return result

    return wrapper


def tomato(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print("tomato")
        return result

    return wrapper


def meat(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print("meat")
        return result

    return wrapper


@bread
@meat
@tomato
@salat
def make_sandwich():
    pass


def main():
    make_sandwich()


if __name__ == "__main__":
    main()
