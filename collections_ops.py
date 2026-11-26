
def collection_analysis(df):
    if df is None or df.empty:
        print("No student data available.")
        return

    # List of student records
    student_list = df.to_dict("records")

    # Tuple of subjects
    subjects = ("maths", "science", "english")

    # Unique departments and cities
    departments = set(df["department"])
    cities = set(df["city"])

    # Department frequency dictionary
    department_count = df["department"].value_counts().to_dict()

    print("\n========== COLLECTION ANALYSIS ==========")

    print("\nTotal student records:", len(student_list))
    print("First student:", student_list[0])

    print("\nSubjects tuple:", subjects)

    print("\nUnique departments:", departments)
    print("Unique cities:", cities)

    print("\nDepartment frequency:")
    print(department_count)

    print("\nSorted students by name:")
    sorted_students = sorted(
        student_list,
        key=lambda student: student["name"]
    )

    for student in sorted_students:
        print(student["name"])

    print("=========================================")
