from pathlib import Path

data_file = Path(__file__).resolve().parent / "inputs/Day_10.txt"
with data_file.open() as file:
    data = file.read().strip().splitlines()


