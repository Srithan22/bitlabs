def calculate_average(students):
    averages = {}
    for student, marks in students.items():
        averages[student] = round(sum(marks) / len(marks), 2)
    return averages

def find_top_performer(averages):
    return max(averages, key=averages.get)


if __name__ == "__main__":
    students = {"John": [85, 78, 92], "Alice": [88, 79, 95], "Bob": [70, 75, 80]}
    averages = calculate_average(students)
    print("Average Marks:", averages)
    top = find_top_performer(averages)
    print("Top Performer:", top)
