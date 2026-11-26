
from collections_ops import collection_analysis
from numpy_analysis import numpy_statistics
from pandas_analysis import pandas_analysis
from reports import generate_all_reports
from data_loader import load_csv
from data_cleaning import clean_data


# Clean student data
students = load_csv("students.csv")
original_students = students.copy()

cleaned_students = clean_data(
    students,
    id_column="student_id",
    numeric_columns=[
        "maths", "science", "english", "attendance_pct"
    ],
    text_columns=[
        "name", "department", "gender", "city"
    ]
)

collection_analysis(cleaned_students)
numpy_statistics(cleaned_students)


# Clean sales data
sales = load_csv("sales.csv")
original_sales = sales.copy()

cleaned_sales = clean_data(
    sales,
    id_column="order_id",
    numeric_columns=["quantity", "unit_price"],
    text_columns=["product", "category", "region", "order_date"]
)


# Load department data
departments = load_csv("departments.csv")


print("\nCleaned Sales Data:")
print(cleaned_sales)


# Pandas analysis
student_analysis = pandas_analysis(
    cleaned_students,
    cleaned_sales,
    departments
)


# Generate reports
generate_all_reports(
    original_students,
    cleaned_students,
    original_sales,
    cleaned_sales
)
