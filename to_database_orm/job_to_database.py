from sqlalchemy.orm import Session
from student_app.moudle_database_orm.student_database import Student, Student_Course, Student_Job
from student_app.moudule_api_pydantic.stu_api import Stu, Stu_course, Stu_job


def post_job(conn: Session, stu_job: Stu_job):
    try:
        job = Student_Job(**stu_job.dict())
        conn.add(job)
        conn.commit()
    except Exception as e:
        raise e
    finally:
        conn.close()
    return job

def get_job_stuno(conn: Session, stuno: str):
    return conn.query(Student_Job).filter_by(stuno=stuno).first()
def get_job_company(conn: Session, company: str):
    return conn.query(Student_Job).filter_by(company=company).first()
def get_job_salary(conn: Session, max_salary: int, min_salary: int):
    result =  conn.query(Student_Job).filter(Student_Job.salary >= min_salary).filter(Student_Job.salary <= max_salary).all()
    list1 = [row for row in result]
    return list1

def put_job(conn: Session, job: Stu_job):
    update_data = {idx: val for idx, val in job.dict().items() if idx != 'jobno'}
    try:
        conn.query(Student_Job).filter(Student_Job.stuno == job.stuno).filter(Student_Job.company ==job.company).update(update_data)
        conn.commit()
    except Exception as e:
        raise e
    finally:
        conn.close()
    return job

def del_job(conn: Session, stuno: str, company: str):
    try:
        conn.query(Student_Job).filter(Student_Job.stuno == stuno).filter(Student_Job.company == company).delete()
        conn.commit()
    except Exception as e:
        raise e
    finally:
        conn.close()
    return "删除成功"



