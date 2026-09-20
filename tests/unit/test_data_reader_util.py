"""Unit tests for local fixture readers; no browser or remote service is required."""

import json
import tempfile
import unittest
from pathlib import Path

from utilities.data_reader_util import DataReadError, read_csv_data, read_json_data


class DataReaderTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.fixture_dir = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_read_json_data_preserves_object_value_order(self):
        fixture = self.fixture_dir / "login.json"
        fixture.write_text(json.dumps([{"email": "user@example.com", "valid": True}]))

        self.assertEqual(read_json_data(str(fixture)), [("user@example.com", True)])

    def test_read_csv_data_uses_header_order(self):
        fixture = self.fixture_dir / "login.csv"
        fixture.write_text("email,expected\nuser@example.com,success\n")

        self.assertEqual(read_csv_data(str(fixture)), [("user@example.com", "success")])

    def test_invalid_json_raises_a_clear_error(self):
        fixture = self.fixture_dir / "broken.json"
        fixture.write_text("not valid json")

        with self.assertRaises(DataReadError):
            read_json_data(str(fixture))

    def test_missing_file_raises_data_read_error(self):
        with self.assertRaises(DataReadError):
            read_json_data(str(self.fixture_dir / "non_existent.json"))
