# I wrote this function to calculate the average score
def calculate_average(scores_list):
    total = 0

    for score in scores_list:
        total += score

    average = total / len(scores_list)

    return average


# This function gives grade and remark
def get_grade(average):

    if average >= 70:
        return "A - Excellent"

    elif average >= 60:
        return "B - Very Good"

    elif average >= 50:
        return "C - Good"

    elif average >= 45:
        return "D - Fair"

    elif average >= 40:
        return "E - Pass"

    else:
        return "F - Fail"


def rank_students(student_data):

    result = []

    # Calculate average and grade for everybody
    for student in student_data:

        name = student[0]
        scores = student[1]

        average = calculate_average(scores)
        grade = get_grade(average)

        result.append([name, average, grade])

    # Sorting using nested loops
    for i in range(len(result)):

        for j in range(i + 1, len(result)):

            if result[j][1] > result[i][1]:

                temp = result[i]
                result[i] = result[j]
                result[j] = temp

    print("\nSTUDENT PERFORMANCE TABLE")
    print("-" * 55)
    print("Pos\tName\t\tAverage\t\tGrade")
    print("-" * 55)

    position = 1

    for student in result:
        print(position, "\t", student[0], "\t", round(student[1],2), "\t\t", student[2])
        position += 1


student_data = [

    ("Precious", [78, 80, 75, 90]),
    ("Samuel", [65, 60, 67, 63]),
    ("Miracle", [91, 88, 95, 90]),
    ("David", [55, 50, 60, 58]),
    ("Favour", [70, 72, 74, 69])

]

rank_students(student_data)