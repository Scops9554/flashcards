import time
from random import shuffle
import os


def new(filename) -> None:
    title: str = input("question: ")

    pts: list[str] = []
    pt: str = input()
    while pt != "xxx" or len(pts) < 1:
        if pts != 'xxx':
            pts.append(pt)
        pt: str = input()

    with open(filename, "a") as file:
        card = "||".join([title] + pts) + "\n"
        file.write(card)


def read_cards(filename) -> list:
    with open(filename, "r") as file:
        lines = file.readlines()
        cards = [line.split("||") for line in lines]
    return cards


def show_card(card: list[str]) -> str:
    showing_q = True
    os.system("clear")

    while True:
        if showing_q:
            print(card[0])
        else:
            for line in card[1:]:
                print(line)

        print('\n')

        desc = input("complete [c] \nredo [r] \nflip [Enter] \n")
        if desc == "c":
            return "complete"
        elif desc == "r":
            return "redo"
        else:
            showing_q = not showing_q
            os.system("clear")


def proccess_deck(filename) -> None:
    cards: list = read_cards(filename)
    shuffle(cards)

    while len(cards) != 0:
        result: str = show_card(cards[0])
        card = cards.pop(0)
        if result == "redo":
            cards.append(card)

    os.system('clear')
    print('all finished')


def select_option(options: list[str], kind: str) -> str:
    opt_numbers = {k: v for k, v in zip([i for i in range(1, len(options) + 1)], options)}
    choice = ''

    while True:
        print(f'please select a {kind}')
        for num, name in opt_numbers.items():
            print(f'[{num}] [{name}]')

        choice = int(input().replace(' ', ''))

        os.system('clear')

        if choice in opt_numbers:
            return opt_numbers[choice]


def select_unit() -> str:
    with open(f'subject-units.txt', "r") as file:
        pairs = [line.split('>>') for line in file.readlines()]

    for i in range(len(pairs)):
        pairs[i][1] = pairs[i][1].rstrip('\n')

    if len(pairs) == 0:
        return ''

    sub_units = {}
    for pair in pairs:
        if pair[0] in sub_units:
            sub_units[pair[0]].append(pair[1])
        else:
            sub_units[pair[0]] = [pair[1]]


    subject = select_option(list(sub_units.keys()), 'subject')
    unit = select_option(sub_units[subject], 'unit')

    return f'{subject}/{unit}.txt'


def new_subject(subject: str):
    try:
        os.mkdir(subject)
        print(f'subject: {subject} was successfully created')

    except FileExistsError:
        print(f'subject: {subject} already exists')

    except Exception as e:
        print(f'error -- {e}')


def new_unit(subject: str, unit: str) -> None:
    try:
        file = open(f'{subject}/{unit}.txt', 'x')
        file.close()

        with open('subject-units.txt', 'a') as file:
            file.write(f'{subject}>>{unit}')

        print('deck was created successfully')

    except FileExistsError:
        print(f'unit: {unit} already exists')

    except Exception as e:
        print(f'error -- {e}')


menu = """
[1] select unit
[2] new unit
[3] new subject
[4] add card to a unit
[5] quit

"""


def main():
    while True:
        choice = int(input(menu))

        if choice == 1:
            path = select_unit()
            if path != '':
                proccess_deck(path)

        elif choice == 2:
            subject = input('subject name: ').lower()
            unit = input('unit name: ').lower()
            new_unit(subject, unit)

        elif choice == 3:
            subject = input('subject name: ')
            new_subject(subject)

        elif choice == 4:
            path = select_unit()
            while True:
                new(path)
                another = input('press enter for a new flashcard')
                if another != '':
                    break

        elif choice == 5:
            quit()

        else:
            print('not a valid input')

        input('press enter to continue: ')
        os.system('clear')


if __name__ == "__main__":
    main()
