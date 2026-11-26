
import numpy as np


def numpy_statistics(df):
    if df is None or df.empty:
        print("No student data available.")
        return

    subjects = ["maths", "science", "english"]

    marks = df[subjects].to_numpy(dtype=float)

    print("\n========== NUMPY ANALYSIS ==========")

    print("\nArray:")
    print(marks)

    print("\nArray Shape:", marks.shape)
    print("Dimensions:", marks.ndim)
    print("Data Type:", marks.dtype)

    print("\nSubject-wise Mean:")
    print(np.mean(marks, axis=0))

    print("\nSubject-wise Median:")
    print(np.median(marks, axis=0))

    print("\nSubject-wise Standard Deviation:")
    print(np.std(marks, axis=0))

    print("\nSubject-wise Variance:")
    print(np.var(marks, axis=0))

    print("\nMinimum Marks:", np.min(marks))
    print("Maximum Marks:", np.max(marks))

    print("\n75th Percentile:")
    print(np.percentile(marks, 75, axis=0))

    # Row-wise average
    average = np.mean(marks, axis=1)

    print("\nStudent Averages:")
    print(average)

    # Boolean filtering
    high_performers = df[average >= 75]
    print("\nStudents with Average >= 75:")
    print(high_performers["name"].tolist())

    # Min-max normalization
    normalized = (marks - np.min(marks)) / (
        np.max(marks) - np.min(marks)
    )

    print("\nNormalized Marks:")
    print(normalized)

    # Using where()
    result = np.where(average >= 75, "Good", "Needs Improvement")
    print("\nPerformance Results:")
    print(result)

    # Using argsort()
    ranking = np.argsort(average)[::-1]
    print("\nStudent Ranking:")
    for position, index in enumerate(ranking, start=1):
        print(position, df.iloc[index]["name"], round(average[index], 2))

    # Using clip()
    clipped_marks = np.clip(marks, 0, 100)
    print("\nClipped Marks:")
    print(clipped_marks)

    print("====================================")
