import unittest
import tempfile
from pathlib import Path

from src.validate_sensor_data import validate_sensor_data


class TestSensorValidation(unittest.TestCase):

    def test_missing_required_column(self):
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".csv", delete=False
        ) as file:
            file.write("timestamp,sensor_id\n")
            file.write("2025-01-01,S001\n")
            filename = file.name

        try:
            result = validate_sensor_data(filename)
            self.assertFalse(result)
        finally:
            Path(filename).unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
