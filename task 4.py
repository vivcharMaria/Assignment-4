processed_results = [
{'student_name': 'Анна', 'score': 91, 'passed': True},
{'student_name': 'Богдан', 'score': 58, 'passed': False},
{'student_name': 'Вікторія', 'score': 75, 'passed': True},
{'student_name': 'Григорій', 'score': 45, 'passed': False}
]

successful_students = []
for key in processed_results:
    if key["passed"] == True:
        successful_students.append(key)
print ("Загалом склали екзамен", len(successful_students), "осіб")
suma = 0
for key in successful_students:
    suma += key["score"]
print("середній бал тих, хто склав екзамен:", suma//len(successful_students))
