"""Import a CSV of delivery notes, trimming whitespace around each field."""

import csv


def read_notes(text):
    rows = csv.DictReader(text.splitlines())
    return {row["order"].strip(): row["note"].strip() for row in rows}
