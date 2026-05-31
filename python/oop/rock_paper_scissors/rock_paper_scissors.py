class Rule:
    _turns = {
        "scissors": "Ножницы",
        "stone": "Камень",
        "paper": "Бумага",
    }

    _win_score = 3

    def get_win_user(self, turn_user1, turn_user2):
        if turn_user1 == turn_user2:
            return 0

        if turn_user1 == self._turns["scissors"]:
            if turn_user2 == self._turns["stone"]:
                return 2
            return 1

        if turn_user1 == self._turns["stone"]:
            if turn_user2 == self._turns["scissors"]:
                return 1
            return 2

        if turn_user1 == self._turns["paper"]:
            if turn_user2 == self._turns["scissors"]:
                return 2
            return 1

        return None


class Game(Rule):
    name = "Камень, Ножницы, Бумага"

    def __init__(self):
        self._name_user1 = ""
        self._name_user2 = ""
        self._score_user1 = 0
        self._score_user2 = 0
        self._turn_user1 = ""
        self._turn_user2 = ""

    def input_name(self):
        self._name_user1 = input("Игрок 1, введите имя: ")
        print('\033c')
        self._name_user2 = input("Игрок 2, введите имя: ")
        print('\033c')

    def start_game(self):
        self.input_name()

        while self._score_user1 < self._win_score and self._score_user2 < self._win_score:
            uncorrect_input = True
            while uncorrect_input:
                print('\033c')
                self._turn_user1 = input(f"{self._name_user1}, введите вариант хода: ")
                if self._turn_user1 not in self._turns.values():
                    input("Некорректный ввод!")
                else:
                    uncorrect_input = False

            uncorrect_input = True
            while uncorrect_input:
                print('\033c')
                self._turn_user2 = input(f"{self._name_user2}, введите вариант хода: ")
                if self._turn_user2 not in self._turns.values():
                    input("Некорректный ввод!")
                else:
                    uncorrect_input = False

            match self.get_win_user(self._turn_user1, self._turn_user2):
                case 0:
                    self._score_user1 += 0.5
                    self._score_user2 += 0.5
                case 1:
                    self._score_user1 += 1
                case 2:
                    self._score_user2 += 1
            print('\033c')
            print(f"Счёт: {self._name_user1} — {self._score_user1}; "
                  f"{self._name_user2} — {self._score_user2}")
            input()


def main():
    game1 = Game()
    game1.start_game()


if __name__ == "__main__":
    main()
