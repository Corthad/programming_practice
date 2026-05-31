combinations_elem = {
    frozenset(("fire", "water")): "steam",
    frozenset(("fire", "earth")): "lava",
    frozenset(("fire", "air")): "smoke",

    frozenset(("water", "earth")): "mud",
    frozenset(("water", "air")): "rain",
    frozenset(("water", "steam")): "cloud",

    frozenset(("earth", "air")): "dust",
    frozenset(("earth", "rain")): "plant",
    frozenset(("earth", "lava")): "stone",
}


class Element:
    def __init__(self, a):
        self._a = a

    def __add__(self, other):
        res = frozenset((self._a, other._a))
        result = combinations_elem.get(res, "")
        if result != "":
            return Element(result)
        return "Oops"

    def __str__(self):
        return self._a


def main():
    water = Element("water")
    fire = Element("fire")
    qqq = Element("qqq")

    print(water + fire)
    print(water + qqq)


if __name__ == "__main__":
    main()
