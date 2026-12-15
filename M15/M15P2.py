"""Problem 2: Car base class and Sportcar derived class."""


class Car:
    DISCOUNT_RATE = 0.90

    def __init__(self, make, model, sticker_price):
        self._make = make
        self._model = model
        self._sticker_price = float(sticker_price)

    def make(self):
        return self._make

    def model(self):
        return self._model

    def sticker_price(self):
        return self._sticker_price

    def discount_price(self):
        """90% of sticker price."""
        return self._sticker_price * self.DISCOUNT_RATE

    def __str__(self):
        return (f"{self._make} {self._model}: sticker ${self.sticker_price():,.2f}, "
                f"discount ${self.discount_price():,.2f}")


class Sportcar(Car):
    OPTION_PRICES = {"wheels": 1000.00, "engine": 3000.00, "interior": 2000.00}

    def __init__(self, make, model, sticker_price):
        super().__init__(make, model, sticker_price)
        self._options = {name: "N" for name in self.OPTION_PRICES}

    def _set(self, name, value):
        value = value.strip().upper()
        if value not in ("Y", "N"):
            raise ValueError("Option must be 'Y' or 'N'.")
        self._options[name] = value

    def sport_wheels(self, value):
        self._set("wheels", value)

    def sport_engine(self, value):
        self._set("engine", value)

    def sport_interior(self, value):
        self._set("interior", value)

    def updated_price(self):
        """Discount price plus the price of every option set to 'Y'."""
        extras = sum(p for n, p in self.OPTION_PRICES.items() if self._options[n] == "Y")
        return self.discount_price() + extras

    def __str__(self):
        opts = "".join(self._options[n] for n in ("wheels", "engine", "interior"))
        return super().__str__() + f", options(W/E/I)={opts}, updated ${self.updated_price():,.2f}"


def main():
    print(Car("Honda", "Civic", 25000))
    print(Car("Toyota", "Camry", 30000))
    print()
    for w in "YN":
        for e in "YN":
            for i in "YN":
                car = Sportcar("Ford", "Mustang", 40000)
                car.sport_wheels(w)
                car.sport_engine(e)
                car.sport_interior(i)
                print(car)
    print()
    s = Sportcar("Chevrolet", "Corvette", 60000)
    s.sport_wheels("Y"); s.sport_engine("Y"); s.sport_interior("Y")
    print(s)


if __name__ == "__main__":
    main()
