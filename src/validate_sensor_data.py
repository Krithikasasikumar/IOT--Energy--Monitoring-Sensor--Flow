import pandas as pd

def validate_sensor_data(input_file):
    data = pd.read_csv(input_file)

    required_columns = [
        "timestamp",
        "sensor_id", 
        "energy_consumption"
    ]

    errors = []

    for column in required_columns:
        if column not in data.columns:
            errors.append(f"Missing column: {column}")

    if errors:
        print("Validation errors:")
        for error in errors:
            print(error)
        return False

    data["energy_consumption"] = pd.to_numeric(
        data["energy_consumption"], errors="coerce"
    )

    invalid_rows = data[data["energy_consumption"].isna()]

    print("Total records:", len(data))
    print("Invalid records:", len(invalid_rows))

    return True


if __name__ == "__main__":
    validate_sensor_data("../practice-data.csv")
