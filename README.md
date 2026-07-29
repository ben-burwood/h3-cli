# H3 CLI

The H3 CLI can be used for fairly rudimentary [H3](https://h3geo.org/) usage.

## Features

- [X] Resolution
- [X] Str/Int Conversion
- [X] Lat/Lon Conversion
- [X] Parent Fetch
  - [X] Support GrandParents with `--resolution` Flag
- [X] Children Fetch
- [X] Neighbours Check
- [X] Area Calculation
- [X] Distance Calculation
- [X] Path Calculation
- [X] Grid Ring/Disk

## Installation

Use `uv tool` for easy installation : `uv tool install git+https://github.com/ben-burwood/h3-cli` 

## Usage

`h3-cli`

`<CELL>` can be provided either as string or integer representation.

- `resolution <CELL>` - Returns the resolution of a given H3 index.
- `string <CELL>` - Returns the string representation of a given H3 index.
- `integer <CELL>` - Returns the int representation of a given H3 index.
- `latlon <CELL>` - Returns the latitude and longitude of a given H3 index.
- `latlon --latitude <LATITUDE> --longitude <LONGITUDE> --resolution <RESOLUTION>` - Returns the H3 cell for a given latitude, longitude, and resolution.
- `parent <CELL> --resolution <RESOLUTION>` - Returns the parent of a given H3 index.
- `children <CELL>` - Returns the children of a given H3 index.
- `neighbours <CELL> <CELL>` - Returns whether the given Cells are Neighbours. 
- `area <CELL>` - Returns the area of a provided H3 Cell in square meters.
- `distance <CELL> <CELL>` - Returns the grid distance (hops required) between two H3 Cells.
- `path <CELL> <CELL>` - Returns the path between two H3 Cells.
- `grid <CELL> --k <K>` - Returns the grid ring of cells around a given H3 Cell.
- `grid <CELL> --k <K> --disk` - Returns the grid disk (filled-in disk) of cells around a given H3 Cell.
