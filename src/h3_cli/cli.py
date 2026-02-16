import argparse
from enum import Enum
from typing import Any

import h3


class InvalidH3Cell(ValueError):
    """Raised when an invalid H3 Cell is provided"""


class Command(Enum):
    RESOLUTION = "resolution"
    STRING = "string"
    INTEGER = "integer"


PARSER = argparse.ArgumentParser(prog="H3 CLI", description="H3 CLI is a command-line interface for the Uber H3 Library")
subparsers = PARSER.add_subparsers(dest="command", help="Available Commands")
# Resolution
resolution_parser = subparsers.add_parser(Command.RESOLUTION.value, help="Get the resolution for a provided H3 Cell")
resolution_parser.add_argument("cell", type=str, help="H3 Cell to get the Resolution for")
# String
string_parser = subparsers.add_parser(Command.STRING.value, help="Get the string representation for a provided H3 Cell")
string_parser.add_argument("cell", type=str, help="H3 Cell to get the String representation for")
# Integer
integer_parser = subparsers.add_parser(Command.INTEGER.value, help="Get the integer representation for a provided H3 Cell")
integer_parser.add_argument("cell", type=str, help="H3 Cell to get the Integer representation for")


def _interpret_h3_cell(cell: Any) -> str:
    """Interpret the provided H3 Cell and return the string representation"""
    try:
        cell = int(cell)
        cell = h3.int_to_str(cell)
    except ValueError:
        pass
    if not h3.is_valid_cell(cell):
        raise InvalidH3Cell(cell)
    return cell


def cli() -> None:
    args = PARSER.parse_args()

    match args.command:
        case Command.RESOLUTION.value:
            cell = _interpret_h3_cell(args.cell)
            resolution = h3.get_resolution(cell)
            print(f"Resolution of {cell} : {resolution}")
        case Command.STRING.value:
            cell = _interpret_h3_cell(args.cell)
            print(cell)
        case Command.INTEGER.value:
            cell = _interpret_h3_cell(args.cell)
            print(h3.str_to_int(cell))
        case _:
            PARSER.print_help()
