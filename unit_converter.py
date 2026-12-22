#!/usr/bin/env python3
"""Convert common units: miles/km, Fahrenheit/Celsius, pounds/kg."""
import sys

CONVERSIONS = {
    "mi_to_km": lambda v: v * 1.609344,
    "km_to_mi": lambda v: v / 1.609344,
    "f_to_c": lambda v: (v - 32) * 5 / 9,
    "c_to_f": lambda v: v * 9 / 5 + 32,
    "lb_to_kg": lambda v: v * 0.45359237,
    "kg_to_lb": lambda v: v / 0.45359237,
}


def convert(kind: str, value: float) -> float:
    if kind not in CONVERSIONS:
        raise ValueError(f"Unknown conversion: {kind}. Options: {', '.join(CONVERSIONS)}")
    return CONVERSIONS[kind](value)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(f"Usage: unit_converter.py <{'|'.join(CONVERSIONS)}> <value>")
    print(round(convert(sys.argv[1], float(sys.argv[2])), 4))
