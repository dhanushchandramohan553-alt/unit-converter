"""Smart Unit Converter: length, weight and temperature from the command line."""
import math

LENGTH = {"km": 1000.0, "m": 1.0, "cm": 0.01, "inch": 0.0254}  # in metres
WEIGHT = {"kg": 1000.0, "g": 1.0, "lb": 453.59237}  # in grams
ABSOLUTE_ZERO = {"c": -273.15, "f": -459.67, "k": 0.0}

CATEGORIES = {
    "1": ("Length", list(LENGTH)),
    "2": ("Weight", list(WEIGHT)),
    "3": ("Temperature", ["C", "F", "K"]),
}


def _lookup(table, unit):
    """Return the table entry for a unit, or raise ValueError if unknown."""
    try:
        return table[unit.strip().lower()]
    except KeyError:
        raise ValueError(f"Unknown unit: '{unit}'") from None


def convert_length(value, from_unit, to_unit):
    """Convert a length between km, m, cm and inch."""
    return value * _lookup(LENGTH, from_unit) / _lookup(LENGTH, to_unit)


def convert_weight(value, from_unit, to_unit):
    """Convert a weight between kg, g and lb."""
    return value * _lookup(WEIGHT, from_unit) / _lookup(WEIGHT, to_unit)


def celsius_to_kelvin(value):
    """Convert Celsius to Kelvin."""
    return value + 273.15


def fahrenheit_to_kelvin(value):
    """Convert Fahrenheit to Kelvin."""
    return (value - 32) * 5 / 9 + 273.15


def kelvin_to_celsius(value):
    """Convert Kelvin to Celsius."""
    return value - 273.15


def kelvin_to_fahrenheit(value):
    """Convert Kelvin to Fahrenheit."""
    return (value - 273.15) * 9 / 5 + 32


def convert_temperature(value, from_unit, to_unit):
    """Convert between C, F and K, rejecting values below absolute zero."""
    to_kelvin = {"c": celsius_to_kelvin, "f": fahrenheit_to_kelvin, "k": float}
    from_kelvin = {"c": kelvin_to_celsius, "f": kelvin_to_fahrenheit, "k": float}
    convert_in = _lookup(to_kelvin, from_unit)
    convert_out = _lookup(from_kelvin, to_unit)
    if value < _lookup(ABSOLUTE_ZERO, from_unit):
        raise ValueError("Temperature is below absolute zero.")
    return convert_out(convert_in(value))


CONVERTERS = {"1": convert_length, "2": convert_weight, "3": convert_temperature}


def ask_value():
    """Ask until the user types a finite number."""
    while True:
        try:
            value = float(input("Enter value: "))
            if math.isfinite(value):
                return value
        except ValueError:
            pass
        print("That is not a valid number. Please try again.")


def ask_unit(prompt, units):
    """Ask until the user types one of the listed units."""
    while True:
        unit = input(prompt).strip().lower()
        if unit in [u.lower() for u in units]:
            return unit
        print(f"Unknown unit. Choose from: {', '.join(units)}")


def run():
    """Show the menu and convert until the user quits."""
    print("=== Smart Unit Converter ===")
    while True:
        print("\n1. Length\n2. Weight\n3. Temperature\n4. Quit")
        choice = input("Choose an option (1-4): ").strip()
        if choice == "4":
            return
        if choice not in CATEGORIES:
            print("Invalid choice. Please enter 1, 2, 3 or 4.")
            continue

        name, units = CATEGORIES[choice]
        print(f"{name} units: {', '.join(units)}")
        from_unit = ask_unit("Convert from: ", units)
        to_unit = ask_unit("Convert to: ", units)
        value = ask_value()

        try:
            result = CONVERTERS[choice](value, from_unit, to_unit)
            if not math.isfinite(result):
                raise ValueError("That number is too large to convert.")
        except ValueError as error:
            print(f"Error: {error}")
        else:
            print(f"Result: {value:.10g} {from_unit} = {result:.10g} {to_unit}")


def main():
    """Run the program, exiting cleanly on Ctrl+C or end of input."""
    try:
        run()
    except (KeyboardInterrupt, EOFError):
        print()
    print("Goodbye!")


if __name__ == "__main__":
    main()
