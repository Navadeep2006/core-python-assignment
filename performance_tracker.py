def calculate_average(marks):
    return sum(marks) / len(marks)

students = {"John": [85, 78, 92], "Alice": [88, 79, 95], "Bob": [70, 75, 80]}
average_marks = {name: round(calculate_average(scores), 2) for name, scores in students.items()}
top_performer = max(average_marks, key=average_marks.get)

print("Average Marks:", average_marks)
print("Top Performer:", top_performer)
