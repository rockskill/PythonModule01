#!/usr/bin/env python3

class Plant:
    def __init__(self,
                 name: str | None = None,
                 height: float | None = None,
                 age: int | None = None) -> None:
        if (isinstance(height, float) and height >= 0 or height is None)\
                and (isinstance(age, int) and age >= 0 or age is None):
            self._name = name
            self._height = height
            self._age = age

    def get_name(self) -> str | None:
        return self._name

    def get_height(self) -> float | None:
        return self._height

    def get_age(self) -> int | None:
        return self._age

    def set_name(self, name: str | None) -> None:
        self._name = name

    def set_height(self, height: float | None) -> None:
        if isinstance(height, float):
            if height >= 0:
                self._height = height
                print(f'Height updated: {self.get_height()}cm')
            else:
                name: str | None = self.get_name()
                if isinstance(name, str):
                    print(f'{name.capitalize()}: ', end='')
                else:
                    print(f'{name}: ', end='')
                print('Error, height can\'t be negative')
                print('Height update rejected')
        else:
            self._height = height

    def set_age(self, age: int | None) -> None:
        if isinstance(age, int):
            if age >= 0:
                self._age = age
                print(f'Age updated: {self.get_age()} days')
            else:
                name: str | None = self.get_name()
                if isinstance(name, str):
                    print(f'{name.capitalize()}: ', end='')
                else:
                    print(f'{name}: ', end='')
                print('Error, age can\'t be negative')
                print('Age update rejected')
        else:
            self._age = age

    def show(self) -> None:
        name: str | None = self.get_name()
        if isinstance(name, str):
            print(f'{name.capitalize()}', end='')
        else:
            print(f'{name}', end='')
        height: float | None = self.get_height()
        if isinstance(height, float):
            print(f': {round(height, 1)}')
        else:
            print(f': {height}', end='')
        print(f'cm, {self.get_age()} days old')


if __name__ == '__main__':
    print('=== Garden Security System ===')
    rose = Plant('rose', 15.0, 10)
    if rose is not None:
        print('Plant created: ', end='')
        rose.show()

        print()
        rose.set_height(25)
        rose.set_age(30)

        print()
        rose.set_height(-1)
        rose.set_age(-1)

        print()
        print('Current state: ', end='')
        rose.show()
