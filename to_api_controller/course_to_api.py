from fastapi import Depends, APIRouter, Query
from sqlalchemy.orm import Session
from starlette import status
from student_app.config.database_link import Base, engine, MySQL_link
from student_app.to_database_orm import course_to_database
from student_app.moudule_api_pydantic.stu_api import Stu, Stu_course, Stu_job

app_course = APIRouter()
Base.metadata.create_all(bind=engine)


@app_course.post('/post')
async def post_score(score: Stu_course, conn: Session = Depends(MySQL_link)):
    return course_to_database.post_course(conn, score)

@app_course.get('/get_score')
async def get_score(
        stuno: str = Query(None, description="学生编号"),
        course: str  = Query(None, description="课程科目"),
        seq: int  = Query(None, description="第几周考试"),
        conn: Session = Depends(MySQL_link)):
    return course_to_database.get_score(conn, stuno, course, seq)

@app_course.put('/update_score')
async def put_score(score: Stu_course, conn: Session = Depends(MySQL_link)):
    return course_to_database.put_score(conn, score)

@app_course.delete('/delete_score')
async def del_score(
        stuno: str = Query(2025001, description="学生编号"),
        course: str  = Query(None, description="课程编号"),
        seq: int  = Query(None, description="第几次考试"),
        conn: Session = Depends(MySQL_link)):
    return course_to_database.del_score(conn, stuno, course, seq)

