from pathlib import Path
import pandas as pd

DATA_FOLDER = Path(__file__).resolve().parent / "data"


def load_csv(filename):
    file_path = DATA_FOLDER / filename

    if not file_path.exists():
        print(f"Error: {filename} not found.")
        return None

    try:
        data = pd.read_csv(file_path)
        print(f"\nLoaded: {filename}")
        print("Rows and columns:", data.shape)
        print("Columns:", list(data.columns))
        return data

    except pd.errors.EmptyDataError:
        print(f"Error: {filename} is empty.")
        return None


def load_all_data():
    students = load_csv("students.csv")
    sales = load_csv("sales.csv")
    departments = load_csv("departments.csv")

    return students, sales, departments


if __name__ == "__main__":
    students, sales, departments = load_all_data()

    if students is not None:
        print("\nStudent Data Preview:")
        print(students.head())

    if sales is not None:
        print("\nSales Data Preview:")
        print(sales.head())

    if departments is not None:
        print("\nDepartment Data Preview:")
        print(departments.head())