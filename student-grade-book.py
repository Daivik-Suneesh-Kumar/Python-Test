students = {
    "Aarav" : 92,
    "Diya" : 75,
    "Kabir" : 65,
    "Meera" : 80,
    "Rohan" : 30
}
for name,score in students.items():
    print(name, ":", score)

total = 0
for score in students.values():
    total = total + score

avg = total / len(students)
print("\nClass Average:",avg)

top_score = max(students.values())
bottom_score = min(students.values())

for name,score in students.items():
    if score == top_score:
        print("Top Score:",name, "-", score)
    if score == bottom_score:
        print("Bottom Score:",name, "-", score)

search_name = input("\nEnter a name to search:")

score = students.get(search_name)

if score is not None:
    print(search_name,"'s Score is:",score)
else:
    print("Student not found!")
