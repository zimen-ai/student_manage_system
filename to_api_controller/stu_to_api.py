import uuid
from typing import Optional
from fastapi import Depends, APIRouter, Query
from sqlalchemy.orm import Session
from starlette import status
from student_app.config.database_link import Base, engine, MySQL_link
from student_app.to_database_orm import student_to_database
from student_app.moudule_api_pydantic.stu_api import Stu, Stu_course, Stu_job

app_stu = APIRouter()
Base.metadata.create_all(bind=engine)

@app_stu.post('/post')
async def post_student(stu: Stu, conn: Session = Depends(MySQL_link)):
    return student_to_database.post_stu(conn, stu)

@app_stu.get('/student')
async def get_stuno(
        stuno: str = Query(None, description="学号"), sname: str = Query(None, description="姓名"), classno: str = Query(None, description="班级"), conn: Session = Depends(MySQL_link)):
    return student_to_database.get_stuno(conn, stuno, sname, classno)

@app_stu.put('/update/{stuno}')
async def put_student(
        stuno: str,
        classno: str = Query(None, description="学号"),
        sname: str = Query(None, description="姓名"),
        hometown: str = Query(None, description="籍贯"),
        college: str = Query(None, description="毕业院校"),
        major: str = Query(None, description="专业"),
        school_date: str = Query(None, description="入学时间"),
        graduate_date: str = Query(None,description="毕业时间"),
        degree: str = Query(None, description="学位"),
        advisor_id: str = Query(None, description="顾问编号"),
        age: str = Query(None, description="年龄"),
        sex: str = Query(None,description="性别")
        , conn: Session = Depends(MySQL_link)):
    return student_to_database.put_stu(conn, stuno, classno, sname, hometown, college, major, school_date, graduate_date, degree, advisor_id, age, sex)