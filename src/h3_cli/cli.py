import argparse
import sys
from enum import Enum
from typing import Any

import h3


class InvalidH3Cell(ValueError):
    """Raised when an invalid H3 Cell is provided"""

    @staticmethod
    def check(cell: str) -> None:
        if not h3.is_valid_cell(cell):
            raise InvalidH3Cell(cell)


class InvalidResolution(ValueError):
    """Raised when an invalid Resolution is provided"""

    @staticmethod
    def range_check(resolution: int) -> None:
        if resolution < 0 or resolution > 15:
            raise InvalidResolution(f"Provided Resolution {resolution} is invalid for H3")


class Command(Enum):
    INFO = "info"
    RESOLUTION = "resolution"
    STRING = "string"
    INTEGER = "integer"
    LATLON = "latlon"
    PARENT = "parent"
    CHILDREN = "children"
    NEIGHBOURS = "neighbours"
    AREA = "area"
    DISTANCE = "distance"
    PATH = "path"
    GRID = "grid"


PARSER = argparse.ArgumentParser(prog="H3 CLI", description="H3 CLI is a command-line interface for the Uber H3 Library")
subparsers = PARSER.add_subparsers(dest="command", help="Available Commands")
# Info
info_parser = subparsers.add_parser(Command.INFO.value, help="Print an info block for a provided H3 Cell")
info_parser.add_argument("cell", type=str, help="H3 Cell to print info for")
# Resolution
resolution_parser = subparsers.add_parser(Command.RESOLUTION.value, help="Get the resolution for a provided H3 Cell")
resolution_parser.add_argument("cell", type=str, help="H3 Cell to get the Resolution for")
# String
string_parser = subparsers.add_parser(Command.STRING.value, help="Get the string representation for a provided H3 Cell")
string_parser.add_argument("cell", type=str, help="H3 Cell to get the String representation for")
# Integer
integer_parser = subparsers.add_parser(Command.INTEGER.value, help="Get the integer representation for a provided H3 Cell")
integer_parser.add_argument("cell", type=str, help="H3 Cell to get the Integer representation for")
# Latitude/Longitude
latlon_parser = subparsers.add_parser(Command.LATLON.value, help="Convert H3 Cell to Latitude/Longitude")
latlon_parser.add_argument("cell", type=str, nargs="?", help="H3 Cell to get the Latitude/Longitude for")
latlon_parser.add_argument("--latitude", type=float, required=False, help="Latitude to get the H3 Cell for")
latlon_parser.add_argument("--longitude", type=float, required=False, help="Longitude to get the H3 Cell for")
latlon_parser.add_argument("--resolution", type=int, required=False, help="Resolution of the H3 Cell")
# Parent
parent_parser = subparsers.add_parser(Command.PARENT.value, help="Get the parent for a provided H3 Cell")
parent_parser.add_argument("cell", type=str, help="H3 Cell to get the Parent for")
parent_parser.add_argument("--resolution", type=int, required=False, help="Resolution of the parent")
# Child
child_parser = subparsers.add_parser(Command.CHILDREN.value, help="Get the children for a provided H3 Cell")
child_parser.add_argument("cell", type=str, help="H3 Cell to get the Children for")
child_parser.add_argument("--resolution", type=int, required=False, help="Resolution of the children")
child_parser.add_argument("--python", action="store_true", help="Return the children as a Python List")
# Neighbour
neighbour_parser = subparsers.add_parser(Command.NEIGHBOURS.value, help="Return whether the 2 H3 Cells are neighbours")
neighbour_parser.add_argument("cell1", type=str, help="H3 Cell 1")
neighbour_parser.add_argument("cell2", type=str, help="H3 Cell 2")
# Area
area_parser = subparsers.add_parser(Command.AREA.value, help="Get the area of a provided H3 Cell in square meters")
area_parser.add_argument("cell", type=str, help="H3 Cell to get the area for")
area_parser.add_argument("--km", action="store_true", help="Return the area in square kilometers")
# Distance
distance_parser = subparsers.add_parser(Command.DISTANCE.value, help="Get the grid distance between 2 H3 Cells")
distance_parser.add_argument("cell1", type=str, help="H3 Cell 1")
distance_parser.add_argument("cell2", type=str, help="H3 Cell 2")
# Path
path_parser = subparsers.add_parser(Command.PATH.value, help="Get the path between 2 H3 Cells")
path_parser.add_argument("cell1", type=str, help="H3 Cell 1")
path_parser.add_argument("cell2", type=str, help="H3 Cell 2")
# Grid
grid_parser = subparsers.add_parser(Command.GRID.value, help="Get the grid ring/disk for a provided H3 Cell")
grid_parser.add_argument("cell", type=str, help="H3 Cell to get the grid for")
grid_parser.add_argument("--disk", action="store_true", help="Return the 'filled-in disk' of cells")
grid_parser.add_argument("--k", type=int, default=1, help="Radius of the disk in grid distance (i.e. number of rings)")


def _interpret_h3_cell(cell: Any) -> str:
    """Interpret the provided H3 Cell and return the string representation"""
    try:
        cell = int(cell)
        cell = h3.int_to_str(cell)
    except ValueError:
        pass
    InvalidH3Cell.check(cell)
    return cell


def _print_info(cell: str) -> None:
    """Print a simple info block for the provided H3 Cell"""
    latitude, longitude = h3.cell_to_latlng(cell)
    lines = [
        f"Hex         : {cell}",
        f"Integer     : {h3.str_to_int(cell)}",
        f"Resolution  : {h3.get_resolution(cell)}",
        f"Base Cell   : {h3.get_base_cell_number(cell)}",
        f"Pentagon    : {h3.is_pentagon(cell)}",
        f"Center      : {latitude}, {longitude}",
        f"Area (km^2) : {h3.cell_area(cell, unit='km^2')}",
    ]
    print("\n".join(lines))


def cli() -> None:
    # Allow `h3 <CELL>` as a shorthand for `h3 info <CELL>` when the first
    # argument is not a known subcommand or an option flag.
    argv = sys.argv[1:]
    commands = {c.value for c in Command}
    if argv and argv[0] not in commands and not argv[0].startswith("-"):
        argv = [Command.INFO.value, *argv]

    args = PARSER.parse_args(argv)

    try:
        command = Command(args.command)
    except KeyError:
        print(f"Invalid command: {args.command}")
        PARSER.print_help()
        return

    match command:
        case Command.INFO:
            cell = _interpret_h3_cell(args.cell)
            _print_info(cell)
        case Command.RESOLUTION:
            cell = _interpret_h3_cell(args.cell)
            resolution = h3.get_resolution(cell)
            print(f"Resolution of {cell} : {resolution}")
        case Command.STRING:
            cell = _interpret_h3_cell(args.cell)
            print(cell)
        case Command.INTEGER:
            cell = _interpret_h3_cell(args.cell)
            print(h3.str_to_int(cell))
        case Command.LATLON:
            if args.cell:
                cell = _interpret_h3_cell(args.cell)
                print(h3.cell_to_latlng(cell))
            else:
                if not args.resolution:
                    raise ValueError("Resolution is required")
                if not args.latitude or not args.longitude:
                    raise ValueError("Latitude and Longitude are required")

                print(h3.latlng_to_cell(args.latitude, args.longitude, args.resolution))
        case Command.PARENT:
            cell = _interpret_h3_cell(args.cell)
            cell_resolution = h3.get_resolution(cell)

            target_resolution = args.resolution or (cell_resolution - 1)
            InvalidResolution.range_check(target_resolution)
            if target_resolution >= cell_resolution:
                raise InvalidResolution(f"Provided Resolution ({target_resolution}) is GTE than the Cell Resolution ({cell_resolution})")

            parent = h3.cell_to_parent(cell, target_resolution)
            print(parent)
        case Command.CHILDREN:
            cell = _interpret_h3_cell(args.cell)
            cell_resolution = h3.get_resolution(cell)

            target_resolution = args.resolution or (cell_resolution + 1)
            InvalidResolution.range_check(target_resolution)
            if target_resolution <= cell_resolution:
                raise InvalidResolution(f"Provided Resolution ({target_resolution}) is LTE than the Cell Resolution ({cell_resolution})")

            children = h3.cell_to_children(cell, target_resolution)
            if args.python:
                print(children)
            else:
                print(", ".join(children))
        case Command.NEIGHBOURS:
            cell1 = _interpret_h3_cell(args.cell1)
            cell2 = _interpret_h3_cell(args.cell2)
            print(h3.are_neighbor_cells(cell1, cell2))
        case Command.AREA:
            cell = _interpret_h3_cell(args.cell)
            if args.km:
                print(f"{h3.cell_area(cell, unit='km^2')} km^2")
            else:
                print(f"{h3.cell_area(cell, unit='m^2')} m^2")
        case Command.DISTANCE:
            cell1 = _interpret_h3_cell(args.cell1)
            cell2 = _interpret_h3_cell(args.cell2)
            print(h3.grid_distance(cell1, cell2))
        case Command.PATH:
            cell1 = _interpret_h3_cell(args.cell1)
            cell2 = _interpret_h3_cell(args.cell2)
            print(h3.grid_path_cells(cell1, cell2))
        case Command.GRID:
            cell = _interpret_h3_cell(args.cell)
            k = args.k
            if k < 0:
                raise ValueError("K must be a positive integer")
            if args.disk:
                print(h3.grid_disk(cell, k))
            else:
                print(h3.grid_ring(cell, k))
