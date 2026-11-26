#!/usr/bin/env python3
"""Emit the AI therapist's diagnosis line to standard output."""

import sys

import entry_text


def run():
    sys.stdout.write(entry_text.LINE + "\n")


if __name__ == "__main__":
    run()
