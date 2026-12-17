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

    def grow(self, grow_height: float | None) -> None:
        if isinstance(self._height, float) and\
                isinstance(grow_height, float) and grow_height > 0:
            self._height += grow_height

    def age(self, days: int | None) -> None:
        if isinstance(self._age, int) and\
                isinstance(days, int) and days > 0:
            self._age += days

    def growth_simulation(self,
                          grow_height: float | None = None,
                          days: int | None = None) -> None:
        if grow_height is not None and days is not None:
            print('=== Garden Plant Growth ===')
            init_height: float | None = self.get_height()
            if isinstance(init_height, float):
                for i in range(1, days + 1):
                    self.grow(grow_height)
                    self.age(1)
                    print(f'=== Day {i} ===')
                    self.show()
                    if i % 7 == 0:
                        print('Growth this week: ', end='')
                        week_height: float | None = self.get_height()
                        if isinstance(week_height, float) and\
                                isinstance(init_height, float):
                            print(f'{round(week_height - init_height, 1)}cm')
                        init_height = self.get_height()
                final_height: float | None = self.get_height()
                if isinstance(final_height, float) and\
                        isinstance(init_height, float):
                    print('Growth this week: ', end='')
                    print(f'{round(final_height - init_height, 1)}cm')


if __name__ == '__main__':
    try:
        rose: Plant = Plant('rose', 25.0, 30)
    except Exception as e:
        print(f'Exception caught: "{e}"')
    if rose is not None:
        rose.growth_simulation(0.8, 7)
