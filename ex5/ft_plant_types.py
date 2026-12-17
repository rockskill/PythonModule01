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


class Flower(Plant):
    def __init__(self,
                 name: str | None = None,
                 height: float | None = None,
                 age: int | None = None,
                 color: str | None = None,
                 blooming: bool | None = None) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._blooming = blooming

    def get_color(self) -> str | None:
        return self._color

    def get_blooming(self) -> bool | None:
        return self._blooming

    def set_color(self, color: str | None) -> None:
        self._color = color

    def set_blooming(self, blooming: bool | None) -> None:
        self._blooming = blooming

    def bloom(self) -> None:
        print(f'[asking the {self.get_name()} to bloom]')
        blooming: bool | None = self.get_blooming()
        if isinstance(blooming, bool) and not blooming:
            self.set_blooming(True)

    def show(self) -> None:
        super().show()
        print(f' Color: {self.get_color()}')
        name: str | None = self.get_name()
        if isinstance(name, str):
            print(f' {name.capitalize()} ', end='')
        else:
            print(f' {name} ', end='')
        blooming: bool | None = self.get_blooming()
        if isinstance(blooming, bool):
            if blooming:
                print('is blooming beautifully!')
            else:
                print('has not bloomed yet')


class Tree(Plant):
    def __init__(self,
                 name: str | None = None,
                 height: float | None = None,
                 age: int | None = None,
                 trunk_diameter: float | None = None) -> None:
        if isinstance(trunk_diameter, float) and trunk_diameter > 0\
                or trunk_diameter is None:
            super().__init__(name, height, age)
            self._trunk_diameter = trunk_diameter

    def get_trunk_diameter(self) -> float | None:
        return self._trunk_diameter

    def set_trunk_diameter(self, trunk_diameter: float | None) -> None:
        if isinstance(trunk_diameter, float) and trunk_diameter > 0\
                or trunk_diameter is None:
            self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        name: str | None = self.get_name()
        print(f'[asking the {name} to produce shade]')
        if isinstance(name, str):
            print(f'Tree {name.capitalize()}', end='')
        else:
            print(f'Tree {name}', end='')
        print(f' now produces a shade of {self.get_height()}cm long and\
 {self.get_trunk_diameter()}cm wide.')

    def show(self) -> None:
        super().show()
        print(f' Trunk diameter: {self.get_trunk_diameter()}cm')


class Vegetable(Plant):
    def __init__(self,
                 name: str | None = None,
                 height: float | None = None,
                 age: int | None = None,
                 harvest_season: str | None = None,
                 nutritional_value: int | None = None) -> None:
        if isinstance(harvest_season, str) and\
            harvest_season in [
                'January', 'February', 'March', 'April',
                'May', 'June', 'July', 'August', 'September',
                'October', 'November', 'December'
                ] or harvest_season is None:
            super().__init__(name, height, age)
            self._harvest_season = harvest_season
            self._nutritional_value = nutritional_value

    def get_harvest_season(self) -> str | None:
        return self._harvest_season

    def get_nutritional_value(self) -> int | None:
        return self._nutritional_value

    def set_harvest_season(self, harvest_season: str | None) -> None:
        if isinstance(harvest_season, str) and\
            harvest_season in [
                'January', 'February', 'March', 'April',
                'May', 'June', 'July', 'August', 'September',
                'October', 'November', 'December'
                ] or harvest_season is None:
            self._harvest_season = harvest_season

    def set_nutritional_value(self, nutritional_value: int | None) -> None:
        if isinstance(nutritional_value, int) and nutritional_value >= 0\
                or nutritional_value is None:
            self.nutritional_value = nutritional_value

    def grow(self, height: float | None) -> None:
        actual_height: float | None = self.get_height()
        if isinstance(actual_height, float) and\
                isinstance(height, float) and height > 0:
            self.set_height(actual_height + height)

    def age(self, age: int | None) -> None:
        actual_age: int | None = self.get_age()
        if isinstance(actual_age, int) and\
                isinstance(age, int) and age > 0:
            self.set_height(actual_age + age)

    def grow_ripe(self, height: float, age: int) -> None:
        actual_nutritional_value: int | None = self.get_nutritional_value()
        if isinstance(actual_nutritional_value, int) and\
                actual_nutritional_value >= 0:
            print(f'[make {self.get_name()} grow and age for {age} days]')
            self.grow(height)
            self.age(age)
            self.set_nutritional_value(actual_nutritional_value + age)

    def show(self) -> None:
        super().show()
        print(f' Harvest season: {self.get_harvest_season()}')
        print(f' Nutritional value: {self.get_nutritional_value()}')


if __name__ == '__main__':
    print('=== Garden Plant Types ===')
    print('=== Flower')
    flower = Flower('rose', 15.0, 10, 'red', False)
    if flower is not None:
        flower.show()
        flower.bloom()
        flower.show()

    print()

    print('=== Tree')
    tree = Tree('oak', 200.0, 365, 5.0)
    if tree is not None:
        tree.show()
        tree.produce_shade()

    print()

    print('=== Vegetable')
    vegetable = Vegetable('tomato', 5.0, 10, 'April', 0)
    if vegetable is not None:
        vegetable.show()
        vegetable.grow_ripe(42.0, 20)
        vegetable.show()
