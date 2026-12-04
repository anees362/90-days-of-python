#Student result report

student = {
    "name": "Goku",
    "math": 85,
    "english": 90,
    "science": 75,
    "history": 80
}
print("===== STUDENT REPORT =====")

print("Name: ",student["name"])
total = student["english"] + student["history"] + student["math"] + student["science"]
print("Total: ",total)
average = total / 4
print("Average: ",average)
percentage = total / 400 * 100
print("Percentage:",percentage,"%")

if percentage >= 50:
    print("Result: Pass")
elif percentage < 50:
    print("Result: Fail")

print("==========================")
