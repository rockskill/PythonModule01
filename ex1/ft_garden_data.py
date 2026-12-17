#!/usr/bin/env python3

import sys


class Plant:
    def __init__(self,
                 name: str | None = None,
                 height: int | None = None,
                 age: int | None = None) -> None:
        if (isinstance(height, int) and height >= 0 or height is None)\
                and (isinstance(age, int) and age >= 0 or age is None):
            self._name = name
            self._height = height
            self._age = age

    def get_name(self) -> str | None:
        return self._name

    def get_height(self) -> int | None:
        return self._height

    def get_age(self) -> int | None:
        return self._age

    def set_name(self, name: str | None) -> None:
        self._name = name

    def set_height(self, height: int | None) -> None:
        if isinstance(height, int) and height >= 0 or height is None:
            self._height = height

    def set_age(self, age: int | None) -> None:
        if isinstance(age, int) and age >= 0 or age is None:
            self._age = age

    def show(self) -> None:
        name: str | None = self.get_name()
        if isinstance(name, str):
            print(f'{name.capitalize()}: ', end='')
        else:
            print(f'{name}: ', end='')
        print(f'{self.get_height()}cm, {self.get_age()} days old')


if __name__ == '__main__':
    print('=== Garden Plant Registry ===')
    try:
        rose: Plant = Plant('rose', 25, 30)
    except Exception as e:
        print(f'Exception caught: "{e}"')
        sys.exit(0)
    if rose is not None:
        rose.show()

    try:
        sunflower: Plant = Plant('sunflower', 80, 45)
    except Exception as e:
        print(f'Exception caught: "{e}"')
        sys.exit(0)
    if sunflower is not None:
        sunflower.show()

    try:
        cactus: Plant = Plant('cactus', 15, 120)
    except Exception as e:
        print(f'Exception caught: "{e}"')
        sys.exit(0)
    if cactus is not None:
        cactus.show()
