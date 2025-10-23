exam_results = [
{"student_name": "Анна", "score": 91},
{"student_name": "Богдан", "score": 58},
{"student_name": "Вікторія", "score": 75},
{"student_name": "Григорій", "score": 45}
]
passing_score = 60 # Прохідний бал

for key in exam_results:
    if key ["score"] >= passing_score:
        key["passed"] = True
    else:
        key["passed"] = False
    print(exam_results)
suma = 0
for student in exam_results:
    suma += student["score"]
average = suma / len(exam_results)
print("Середній бал:", average)


