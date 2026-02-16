# H3 CLI

The H3 CLI can be used for fairly rudimentary [H3](https://h3geo.org/) usage.

## Features

- [X] Resolution
- [X] Str/Int Conversion
- [ ] Parent Fetch
  - [ ] Support GrandParents with `--levels` Flag
- [ ] Children Fetch

## Usage

`h3-cli`

`<CELL>` can be provided either as string or integer representation.

- `resolution <CELL>` - Returns the resolution of a given H3 index.
- `string <CELL>` - Returns the string representation of a given H3 index.
- `int <CELL>` - Returns the int representation of a given H3 index.
