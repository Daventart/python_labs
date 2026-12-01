from src.lab08.models import make_student
from src.lab08.serialize import students_from_json, students_to_json

students = students_from_json("data/lab08/students_input.json")

s = make_student("Клод Клодович Клодов", "2007-03-15", "БИВТ-26-6-1", 5.0)
students.append(s)

students_to_json(students, "data/lab08/students_output.json")