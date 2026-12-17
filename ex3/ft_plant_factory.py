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
        if isinstance(height, float) and height >= 0 or height is None:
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
        height: float | None = self.get_height()
        if isinstance(height, float):
            print(f'{round(height, 1)}', end='')
        else:
            print(f'{height}', end='')
        print(f'cm, {self.get_age()} days old')


if __name__ == '__main__':
    print('=== Plant Factory Output ===')

    rose = Plant('rose', 25.0, 30)
    if rose is not None:
        print('Created: ', end='')
        rose.show()

    oak = Plant('oak', 200.0, 365)
    if oak is not None:
        print('Created: ', end='')
        oak.show()

    cactus = Plant('cactus', 5.0, 90)
    if cactus is not None:
        print('Created: ', end='')
        cactus.show()

    sunflower = Plant('sunflower', 80.0, 45)
    if sunflower is not None:
        print('Created: ', end='')
        sunflower.show()

    fern = Plant('fern', 15.0, 120)
    if fern is not None:
        print('Created: ', end='')
        fern.show()
