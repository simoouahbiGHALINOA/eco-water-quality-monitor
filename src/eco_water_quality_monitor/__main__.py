"""Evaluate one synthetic reading against example ranges."""

from . import Range, Reading, evaluate


def main() -> None:
    limits = {
        "ph": Range(6.5, 8.5),
        "turbidity_ntu": Range(0, 5),
        "conductivity_us_cm": Range(0, 1000),
    }
    print(evaluate(Reading(7.2, 1.1, 420), limits))


if __name__ == "__main__":
    main()
