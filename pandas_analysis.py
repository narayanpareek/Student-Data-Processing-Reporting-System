
import pandas as pd


def pandas_analysis(students, sales, departments=None):

    if students is None or students.empty:
        print("No student data available.")
        return

    data = students.copy()
    subjects = ["maths", "science", "english"]

    # Calculate total and average
    data["total"] = data[subjects].sum(axis=1)
    data["average"] = data[subjects].mean(axis=1)
    data["percentage"] = data["total"] / 3

    # Assign grades
    data["grade"] = pd.cut(
        data["average"],
        bins=[-1, 40, 50, 60, 70, 80, 100],
        labels=["F", "E", "D", "C", "B", "A"]
    )

    data["result"] = data[subjects].ge(40).all(axis=1).map(
        {True: "Pass", False: "Fail"}
    )

    print("\n========== PANDAS ANALYSIS ==========")

    # Student performance
    print("\nStudent Performance:")
    print(data[["name", "total", "average", "percentage", "grade", "result"]])

    # Dataset description
    print("\nDataset Description:")
    print(data.describe())

    print("\nDataset Information:")
    data.info()

    print("\nFirst 5 Records:")
    print(data.head())

    print("\nLast 5 Records:")
    print(data.tail())

    # Grouping
    print("\nDepartment-wise Average:")
    print(data.groupby("department", observed=True)["average"].mean())

    print("\nGender-wise Average:")
    print(data.groupby("gender", observed=True)["average"].mean())

    print("\nCity-wise Average:")
    print(data.groupby("city", observed=True)["average"].mean())

    # Sorting and filtering
    print("\nTop 5 Students:")
    print(data.nlargest(5, "average")[["name", "average"]])

    print("\nStudents sorted by department and average:")
    print(data.sort_values(
        ["department", "average"],
        ascending=[True, False]
    )[["name", "department", "average"]])

    print("\nCSE Students:")
    print(data[data["department"] == "CSE"][["name", "average"]])

    print("\nStudents with average >= 75 AND attendance >= 80:")
    print(data[
        (data["average"] >= 75) &
        (data["attendance_pct"] >= 80)
    ][["name", "average", "attendance_pct"]])

    print("\nStudents from CSE OR ECE:")
    print(data[
        data["department"].isin(["CSE", "ECE"])
    ][["name", "department"]])

    # Frequency analysis
    print("\nGrade Frequency:")
    print(data["grade"].value_counts().sort_index())

    print("\nGrade Frequency Percentage:")
    print(data["grade"].value_counts(normalize=True).mul(100).round(2))

    print("\nGender and Department Crosstab:")
    print(pd.crosstab(data["gender"], data["department"]))

    print("\nMost Common City:")
    print(data["city"].mode())

    print("\nLeast Frequent City:")
    print(data["city"].value_counts().sort_values().head(1))

    # Merge department information
    if departments is not None and not departments.empty:
        merged_data = pd.merge(
            data,
            departments,
            on="department",
            how="left"
        )

        print("\nStudent Data with Department Information:")
        print(merged_data[
            ["name", "department", "hod", "building"]
        ])

    # Sales analysis
    if sales is not None and not sales.empty:
        sales_data = sales.copy()

        sales_data["revenue"] = (
            sales_data["quantity"] * sales_data["unit_price"]
        )

        print("\nSales Revenue:")
        print(sales_data[
            ["product", "quantity", "unit_price", "revenue"]
        ])

        print("\nRegion-wise Revenue:")
        print(sales_data.groupby("region")["revenue"].sum())

        print("\nCategory-wise Revenue:")
        print(sales_data.groupby("category")["revenue"].sum())

        print("\nProduct-wise Revenue:")
        print(sales_data.groupby("product")["revenue"].sum())

        print("\nCategory and Region Pivot Table:")
        print(pd.pivot_table(
            sales_data,
            values="revenue",
            index="category",
            columns="region",
            aggfunc="sum",
            fill_value=0
        ))

        # Monthly sales analysis
        sales_data["order_date"] = pd.to_datetime(
            sales_data["order_date"]
        )

        sales_data["month"] = (
            sales_data["order_date"].dt.to_period("M")
        )

        print("\nMonthly Sales Revenue:")
        print(sales_data.groupby("month")["revenue"].sum())

    print("\n=====================================")

    return data
