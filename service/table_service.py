import csv
import os

# dict1 = {
#     "stuno": Student.stuno,
#     "classno": Student.classno,
#     "sname": Student.sname,
#     "hometown": Student.hometown,
#     "college": Student.college,
#     "major": Student.major,
#     "schoo_date":Student.school_date,
#     "graduate_date":Student.graduate_date,
#     "degree": Student.degree,
#     "advisor_id": Student.advisor_id,
#     "age": Student.age,
#     "sex":Student.sex
# }
def Table(cal_table: list):
    header = list(cal_table[0].__dict__.keys())
    with open('D:\AI1027\student_fastapi\student_app\data\students.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not os.path.isfile('D:\AI1027\student_fastapi\student_app\data\students.csv'):
            writer.writerow(header)
        for row in cal_table:
            writer.writerow(list(row.__dict__.values())[1:])

