import requests
import matplotlib.pyplot as plt


# Assumptions:
# 1. Sling Academy API provides student score records.
# 2. All seven subjects have equal weight.
# 3. Subject averages are calculated using all valid student records.
# 4. Invalid student records are skipped and counted.


def fetch_student_data():
    url = "https://api.slingacademy.com/v1/sample-data/files/student-scores.json"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        students = response.json()

        if not isinstance(students, list):
            print("Unexpected API response format.")
            return None

        print("Student data fetched successfully!")
        print("Total records received:", len(students))

        return students

    except requests.exceptions.RequestException as error:
        print("Error fetching student data:", error)
        return None

    except ValueError:
        print("Invalid JSON response received.")
        return None


def calculate_averages(students):
    subjects = {
        "Maths": "math_score",
        "History": "history_score",
        "Physics": "physics_score",
        "Chemistry": "chemistry_score",
        "Biology": "biology_score",
        "English": "english_score",
        "Geography": "geography_score"
    }

    valid_students = []
    subject_totals = {subject: 0 for subject in subjects}

    skipped_count = 0

    for student in students:
        try:
            name = student["first_name"] + " " + student["last_name"]

            scores = {}

            for subject, field in subjects.items():
                score = float(student[field])

                if not 0 <= score <= 100:
                    raise ValueError("Score outside valid range")

                scores[subject] = score

            student_average = sum(scores.values()) / len(scores)

            valid_students.append({
                "name": name,
                "average": student_average
            })

            for subject, score in scores.items():
                subject_totals[subject] += score

        except (KeyError, TypeError, ValueError):
            skipped_count += 1

    if not valid_students:
        return None, None, skipped_count

    subject_averages = {
        subject: total / len(valid_students)
        for subject, total in subject_totals.items()
    }

    return valid_students, subject_averages, skipped_count


def display_results(valid_students, subject_averages, skipped_count):
    if not valid_students:
        print("No valid student records available.")
        return

    class_average = sum(
        student["average"] for student in valid_students
    ) / len(valid_students)

    highest_students = sorted(
        valid_students,
        key=lambda student: student["average"],
        reverse=True
    )[:5]

    lowest_students = sorted(
        valid_students,
        key=lambda student: student["average"]
    )[:5]

    print("\n========== STUDENT SCORE SUMMARY ==========")

    print("\nRecords processed:", len(valid_students))
    print("Records skipped:", skipped_count)

    print("\nClass Average:", round(class_average, 2))

    print("\nSubject Averages:")

    for subject, average in subject_averages.items():
        print(subject + ":", round(average, 2))

    print("\nTop 5 Students:")

    for student in highest_students:
        print(
            student["name"],
            "- Average:",
            round(student["average"], 2)
        )

    print("\nLowest 5 Students:")

    for student in lowest_students:
        print(
            student["name"],
            "- Average:",
            round(student["average"], 2)
        )


def display_chart(subject_averages):
    if not subject_averages:
        return

    subjects = list(subject_averages.keys())
    averages = list(subject_averages.values())

    plt.figure(figsize=(10, 6))

    plt.bar(subjects, averages)

    plt.xlabel("Subjects")
    plt.ylabel("Average Score (%)")
    plt.title("Average Student Scores by Subject")

    plt.ylim(0, 100)

    plt.tight_layout()

    plt.savefig("student_subject_averages.png", dpi=300)

    print("\nChart saved as student_subject_averages.png")

    plt.show()


def main():
    students = fetch_student_data()

    if not students:
        print("No student data available.")
        return

    valid_students, subject_averages, skipped_count = calculate_averages(
        students
    )

    if not valid_students:
        print("No valid student records available.")
        print("Records skipped:", skipped_count)
        return

    display_results(
        valid_students,
        subject_averages,
        skipped_count
    )

    display_chart(subject_averages)


if __name__ == "__main__":
    main()