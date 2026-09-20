"""Readers for structured test-data fixtures."""

import csv
import json
from pathlib import Path
from typing import List, Optional, Tuple

TestDataRow = Tuple[object, ...]


class DataReadError(ValueError):
    """Raised when a fixture cannot be read in the expected format."""


def _read_error(file_path: str, error: Exception) -> DataReadError:
    return DataReadError("Unable to read test data from {!r}: {}".format(file_path, error))


def read_json_data(file_path: str) -> List[TestDataRow]:
    """Return each JSON object in *file_path* as a tuple in key order."""
    try:
        with Path(file_path).open(encoding="utf-8") as data_file:
            records = json.load(data_file)
    except (OSError, json.JSONDecodeError) as error:
        raise _read_error(file_path, error) from error

    if not isinstance(records, list) or not all(isinstance(record, dict) for record in records):
        raise DataReadError("JSON test data must be a list of objects: {!r}".format(file_path))
    return [tuple(record.values()) for record in records]


def read_csv_data(file_path: str) -> List[TestDataRow]:
    """Return each CSV row in header order as a tuple."""
    try:
        with Path(file_path).open(newline="", encoding="utf-8") as data_file:
            reader = csv.DictReader(data_file)
            if not reader.fieldnames:
                message = "CSV test data must include a header row: {!r}".format(file_path)
                raise DataReadError(message)
            return [tuple(row[field] for field in reader.fieldnames) for row in reader]
    except OSError as error:
        raise _read_error(file_path, error) from error


def read_excel_data(file_path: str, sheet_name: Optional[str] = None) -> List[TestDataRow]:
    """Return worksheet rows after the header row from an Excel workbook."""
    try:
        import openpyxl
    except ImportError as error:
        raise RuntimeError("Excel support requires the openpyxl package.") from error

    try:
        workbook = openpyxl.load_workbook(file_path, read_only=True, data_only=True)
        try:
            sheet = workbook[sheet_name] if sheet_name else workbook.active
            return list(sheet.iter_rows(min_row=2, values_only=True))
        finally:
            workbook.close()
    except (OSError, KeyError, ValueError) as error:
        raise _read_error(file_path, error) from error
