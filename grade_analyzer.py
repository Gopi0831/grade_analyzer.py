students = {
    "Alice": [85, 90, 88, 82],
    "Bob": [60, 65, 58, 67],
    "Clara": [95, 98, 94, 98]
}

#processing scores functions
def process_scores(students):
    averages = {}

    for name, scores in students.items():
        total = sum(scores)
        avg = round(total / len(scores), 2)
        averages[name] = avg

    return averages

#Classifying grades
def classify_grades(averages):

    grade_A = 90
    grade_B = 75
    grade_C = 60

    classified = {}

    for name, avg in averages.items():

        if avg >= grade_A:
            grade = "A"
        elif avg >= grade_B:
            grade = "B"
        elif avg >= grade_C:
            grade = "C"
        else:
            grade = "F"

        classified[name] = (avg, grade)

    return classified


#Generate Report
def generate_report(classified, passing_avg=70):

    print("===== Student Grade Report =====")

    passed = 0
    failed = 0

    for name, data in classified.items():
        avg, grade = data

        if avg >= passing_avg:
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"
            failed += 1

        print(f"{name:<10} | Avg: {avg:.2f} | Grade: {grade} | Status: {status}")

    print("================================")
    print("Total Students :", len(classified))
    print("Passed         :", passed)
    print("Failed         :", failed)

    return passed

#Main Function
if __name__ == "__main__":

    averages = process_scores(students)

    classified = classify_grades(averages)

    generate_report(classified)

