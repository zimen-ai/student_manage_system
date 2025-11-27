from fastapi import Depends, APIRouter
from sqlalchemy.orm import Session
from student_app.config.database_link import Base, engine, MySQL_link
from student_app.service import statistics_to_database

app_service = APIRouter()
Base.metadata.create_all(bind=engine)

app_service = APIRouter()
Base.metadata.create_all(bind=engine)

'''
- 查询所有超过30岁的学员的信息
'''
@app_service.get('/gt_age')
async def get_gt_age(age: int, conn: Session = Depends(MySQL_link)):
    stu_30 = statistics_to_database.get_gt_age(conn, age)
    if stu_30:
        return stu_30
    else:
        return {"message": "信息不存在"}

'''
- 统计每个班级男生女生的人数
'''

@app_service.get('/get_boys_girls')
async def get_boys_girls(conn: Session = Depends(MySQL_link)):
    return statistics_to_database.get_boys_girls(conn)

'''
- 查询每次考试成绩都在80分以上的学生的编号，姓名和成绩
'''

@app_service.get('/get_gt_score')
async def get_gt_score(score: int, conn: Session = Depends(MySQL_link)):
    return statistics_to_database.get_gt_score(conn, score)

'''
- 查询有两次以上不及格的学生的姓名，班级和不及格成绩
'''

@app_service.get('/get_fail_score')
async def get_fail_score(conn: Session = Depends(MySQL_link)):
    return statistics_to_database.get_fail_score(conn)

'''
- 统计每次考试每个班级的平均分，按照从高到低排序
'''


@app_service.get('/get_avg_score')
async def get_avg_score(conn: Session = Depends(MySQL_link)):
    return statistics_to_database.get_avg_score(conn)

@app_service.get('/get_highest_salary')
async def get_highest_salary(num: int, conn: Session = Depends(MySQL_link)):
    return statistics_to_database.get_highest_salary(conn, num)
'''
- 统计每个学生的就业时长（offer下发时间-就业开放时间）
'''
@app_service.get('/get_offer_time')
async def get_offer_time(conn: Session = Depends(MySQL_link)):
    return statistics_to_database.get_offer_time(conn)

'''
- 统计每个班级的平均就业时长（只统计进入就业阶段的学生，也就是有就业开放时间）
'''
@app_service.get('/calculate_job_time')
async def get_calculate_job_time(conn: Session = Depends(MySQL_link)):
    return statistics_to_database.calculate_job_time(conn)

@app_service.get('/course_rank')
async def get_course_rank(course: str, seq: int, conn: Session = Depends(MySQL_link)):
    couse_ranked = statistics_to_database.calculate_rank(conn, course, seq)
    if couse_ranked:
        return couse_ranked
    else:
        return {"message": "排名不对劲"}