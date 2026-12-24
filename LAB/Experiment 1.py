
import numpy as np
subjects = ["Math", "Science", "English", "History"]
student_scores = []
for i in range(4):
    print("\nEnter marks for Student", i + 1)
    marks = []
    for subject in subjects:
        mark = float(input("Enter " + subject + " marks: "))
        marks.append(mark)
    student_scores.append(marks)
student_scores = np.array(student_scores)
averages = np.mean(student_scores, axis=0)
print("\nAverage Marks:")
for i in range(4):
    print(subjects[i], ":", averages[i])
index = np.argmax(averages)
print("\nSubject with highest average:", subjects[index])
print("Highest average marks:", averages[index])
