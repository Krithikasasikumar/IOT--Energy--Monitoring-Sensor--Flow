import unittest
import pandas as pd
from src.validate_sensor_data import validate_sensor_data


class TestSensorValidation(unittest.TestCase):

    def test_valid_data(self):
        result = validate_sensor_data("practice-data.csv")
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
