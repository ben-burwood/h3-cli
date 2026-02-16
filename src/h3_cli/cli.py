import argparse

PARSER = argparse.ArgumentParser(prog="H3 CLI", description="H3 CLI is a command-line interface for the Uber H3 Library")


def cli() -> None:
    args = PARSER.parse_args()
