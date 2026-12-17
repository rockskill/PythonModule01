#!/usr/bin/env python3

from __future__ import annotations


class Plant:
    class Statistics:
        def __init__(self) -> None:
            self.grow_calls: int = 0
            self.age_calls: int = 0
            self.show_calls: int = 0

        def display(self) -> str:
            return (
                f"Stats: {self.grow_calls} grow, {self.age_calls} age, "
                f"{self.show_calls} show"
            )

        def extra_display(self) -> str:
            return ""

    def __init__(self,
                 name: str | None = None,
                 height: float | None = None,
                 age: int | None = None) -> None:
        if (isinstance(height, float) and height >= 0 or height is None)\
                and (isinstance(age, int) and age >= 0 or age is None):
            self._name: str | None = name
            self._height: float | None = height
            self._age: int | None = age
            self._statistics = self.Statistics()

    def grow(self, growth: float | None) -> None:
        self._statistics.grow_calls += 1
        if isinstance(growth, float) and growth > 0\
                and isinstance(self._height, float):
            self._height += growth

    def age(self, days: int | None = 1) -> None:
        self._statistics.age_calls += 1
        if isinstance(days, int) and days > 0\
                and isinstance(self._age, int):
            self._age += days

    def show(self) -> None:
        self._statistics.show_calls += 1
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")

    @property
    def name(self) -> str | None:
        return self._name

    @property
    def statistics(self) -> Plant.Statistics:
        return (self._statistics)

    @staticmethod
    def is_older_than_year(age_days: int) -> bool:
        return age_days > 365

    @classmethod
    def create_anonymous(cls) -> Plant:
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(self,
                 name: str | None = None,
                 height: float | None = None,
                 age: int | None = None,
                 color: str | None = None) -> None:
        super().__init__(name, height, age)
        self._color: str | None = color
        self._bloomed: bool = False

    def bloom(self) -> None:
        self._bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    class Statistics(Plant.Statistics):
        def __init__(self) -> None:
            super().__init__()
            self.shade_calls: int = 0

        def extra_display(self) -> str:
            return f"{self.shade_calls} shade"

    def __init__(self,
                 name: str | None,
                 height: float | None,
                 age: int | None,
                 trunk_diameter: float | None) -> None:
        if isinstance(height, float) and height >= 0 or height is None:
            super().__init__(name, height, age)
            self._trunk_diameter = trunk_diameter
            self._statistics: Tree.Statistics = self.Statistics()

    def produce_shade(self) -> None:
        self._statistics.shade_calls += 1
        print(f"Tree {self._name} now produces a shade of ", end='')
        if isinstance(self._height, float)\
                and isinstance(self._trunk_diameter, float):
            print(f"{self._height:.1f}cm long and {self._trunk_diameter:.1f}cm\
 wide.")
        else:
            print(f"{self._height}cm long and {self._trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        if isinstance(self._trunk_diameter, float):
            print(f"Trunk diameter: {self._trunk_diameter:.1f}cm")
        else:
            print(f"Trunk diameter: {self._trunk_diameter}cm")


class Seed(Flower):
    def __init__(self,
                 name: str | None = None,
                 height: float | None = None,
                 age: int | None = None,
                 color: str | None = None) -> None:
        super().__init__(name, height, age, color)
        self._seeds: int | None = None

    def bloom(self) -> None:
        super().bloom()
        self._seeds = 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


def display_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant._name}]")
    print(plant._statistics.display())
    extra: str = plant._statistics.extra_display()
    if extra:
        print(extra)


def main() -> None:
    flower: Flower = Flower("Rose", 15.0, 10, "red")
    tree: Tree = Tree("Oak", 200.0, 365, 5.0)
    seed: Seed = Seed("Sunflower", 80.0, 45, "yellow")
    anonymous: Plant = Plant.create_anonymous()

    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(
        f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}"
    )
    print(
        f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}"
    )

    print()
    print("=== Flower")
    flower.show()
    display_statistics(flower)
    print("[asking the rose to grow and bloom]")
    flower.grow(1.0)
    flower.bloom()
    flower.show()
    display_statistics(flower)

    print()
    print("=== Tree")
    tree.show()
    display_statistics(tree)
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    display_statistics(tree)

    print()
    print("=== Seed")
    seed.show()
    print("[make sunflower grow, age and bloom]")
    seed.grow(1.0)
    seed.age(20)
    seed.bloom()
    seed.show()
    display_statistics(seed)

    print()
    print("=== Anonymous")
    anonymous.show()
    display_statistics(anonymous)


if __name__ == "__main__":
    main()
