from fastapi import Depends, APIRouter
from sqlalchemy.orm import Session
from starlette import status
from student_app.config.database_link import Base, engine, MySQL_link
from student_app.moudule_api_pydantic.stu_api import Stu, Stu_course, Stu_job
from student_app.to_database_orm import job_to_database

app_job = APIRouter()
Base.metadata.create_all(bind=engine)


@app_job.post('/post')
async def post_job(stu_job: Stu_job, conn: Session = Depends(MySQL_link)):
    return job_to_database.post_job(conn, stu_job)
@app_job.get('/get_job_stuno')
async def get_job_stuno(stuno: str, conn: Session = Depends(MySQL_link)):
    return job_to_database.get_job_stuno(conn, stuno)
@app_job.get('/get_job_company')
async def get_job_company(company: str, conn: Session = Depends(MySQL_link)):
    return job_to_database.get_job_company(conn, company)
@app_job.get('/get_job_salary')
async def get_job_salary(max_salary: int, min_salary: int, conn: Session = Depends(MySQL_link)):
    return job_to_database.get_job_salary(conn, max_salary, min_salary)

@app_job.put('/put_job')
async def put_job(stu_job: Stu_job, conn: Session = Depends(MySQL_link)):
    return job_to_database.put_job(conn, stu_job)

@app_job.delete('/delete_job')
async def delete_job(stuno:str, company: str, conn: Session = Depends(MySQL_link)):
    return job_to_database.del_job(conn, stuno, company)
