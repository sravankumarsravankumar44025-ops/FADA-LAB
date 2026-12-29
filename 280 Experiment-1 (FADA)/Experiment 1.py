import csv
import json

# Function to calculate total and grade
def calculate_grade(marks):
    total = sum(marks)

    if total >= 240:
        grade = "A"
    elif total >= 180:
        grade = "B"
    elif total >= 120:
        grade = "C"
    else:
        grade = "F"

    return total, grade


# Create sample CSV file
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Python", "Maths", "AI"])
    writer.writerow([1, "Shiva", 95, 58, 85])
    writer.writerow([2, "Raju", 78, 60, 85])
    writer.writerow([3, "kiran", 50, 80, 65])


# Create supplementary JSON file
supplementary = {
    "1": {"attendance": 85},
    "2": {"attendance": 75},
    "3": {"attendance": 70}
}

with open("data.json", "w") as file:
    json.dump(supplementary, file, indent=4)


# Read JSON data
with open("data.json", "r") as file:
    extra_data = json.load(file)


# Read CSV and process students
students = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        marks = [
            int(row["Python"]),
            int(row["Maths"]),
            int(row["AI"])
        ]

        total, grade = calculate_grade(marks)

        student = {
            "ID": row["ID"],
            "Name": row["Name"],
            "Total": total,
            "Grade": grade,
            "Attendance": extra_data[row["ID"]]["attendance"]
        }

        students.append(student)


# Display results
for student in students:
    print(student)


# Save combined results into JSON
with open("result.json", "w") as file:
    json.dump(students, file, indent=4)

print("Results saved successfully!")
