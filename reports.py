
from pathlib import Path
import pandas as pd

OUTPUT_FOLDER = Path(__file__).resolve().parent / "output"


def generate_student_report(students):
    data = students.copy()
    subjects = ["maths", "science", "english"]

    data["total"] = data[subjects].sum(axis=1)
    data["average"] = data[subjects].mean(axis=1)

    data["grade"] = pd.cut(
        data["average"],
        bins=[-1, 40, 50, 60, 70, 80, 100],
        labels=["F", "E", "D", "C", "B", "A"]
    )

    data["result"] = data[subjects].ge(40).all(axis=1).map(
        {True: "Pass", False: "Fail"}
    )

    report = data.sort_values("average", ascending=False)

    report.to_csv(
        OUTPUT_FOLDER / "student_performance_report.csv",
        index=False
    )

    print("\nSTUDENT PERFORMANCE REPORT")
    print("Total students:", len(data))
    print("Average marks:", round(data["average"].mean(), 2))
    print("Highest average:", round(data["average"].max(), 2))
    print("Pass students:", (data["result"] == "Pass").sum())
    print("Fail students:", (data["result"] == "Fail").sum())

    return report


def generate_sales_report(sales):
    data = sales.copy()

    data["revenue"] = data["quantity"] * data["unit_price"]

    data.to_csv(
        OUTPUT_FOLDER / "business_sales_report.csv",
        index=False
    )

    print("\nBUSINESS SALES REPORT")
    print("Total orders:", len(data))
    print("Total revenue:", data["revenue"].sum())
    print("\nRevenue by region:")
    print(data.groupby("region")["revenue"].sum())

    return data


def generate_quality_report(original, cleaned, filename):
    report = pd.DataFrame({
        "Metric": [
            "Rows before cleaning",
            "Rows after cleaning",
            "Duplicate rows removed",
            "Missing values before cleaning",
            "Missing values after cleaning"
        ],
        "Value": [
            len(original),
            len(cleaned),
            len(original) - len(cleaned),
            int(original.isna().sum().sum()),
            int(cleaned.isna().sum().sum())
        ]
    })

    report.to_csv(
        OUTPUT_FOLDER / f"{filename}_quality_report.csv",
        index=False
    )

    print(f"\n{filename.upper()} DATA QUALITY REPORT")
    print(report)

    return report


def generate_all_reports(
    original_students, cleaned_students,
    original_sales, cleaned_sales
):
    OUTPUT_FOLDER.mkdir(exist_ok=True)

    generate_student_report(cleaned_students)
    generate_sales_report(cleaned_sales)

    generate_quality_report(
        original_students, cleaned_students, "student"
    )

    generate_quality_report(
        original_sales, cleaned_sales, "sales"
    )

    print("\nAll reports generated successfully.")
