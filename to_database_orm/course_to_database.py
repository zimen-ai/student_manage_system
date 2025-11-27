from sqlalchemy import select
from sqlalchemy.orm import Session
from student_app.moudle_database_orm.student_database import Student, Student_Course, Student_Job
from student_app.moudule_api_pydantic.stu_api import Stu, Stu_course, Stu_job


def post_course(conn: Session, stu_course: Stu_course):
    exists = conn.query(Student_Course).filter(Student_Course.stuno == stu_course.stuno).filter(Student_Course.course == stu_course.course).filter(Student_Course.seq == stu_course.seq).first()
    if not exists:
        course = Student_Course(**stu_course.dict())
        conn.add(course)
        conn.commit()
        return course
    else:
        return {"已存在该信息"}


def get_score(conn: Session, stuno: str, course: str, seq: int):
    if stuno is not None and course is not None and seq is not None:
        return conn.query(Student_Course).filter(Student_Course.stuno == stuno).filter(Student_Course.course == course).filter(Student_Course.seq == seq).first()
    elif stuno is not None and course is not None :
        result = conn.query(Student_Course).filter(Student_Course.stuno == stuno).filter(Student_Course.course == course).all()
        list1 = [row for row in result]
        return list1
    elif course is not None:
        result = conn.query(Student_Course).filter(Student_Course.course == course).all()
        list2 = [row for row in result]
        return list2
    else:
        result = conn.execute(select(Student_Course)).scalars().all()
        list3 = [row for row in result]
        print(list3)
        return list3

def put_score(conn: Session, stu_course: Stu_course):
    update_course = {idx: val for idx, val in stu_course.dict().items() if idx != 'courseno'}
    try:
        conn.query(Student_Course).filter(Student_Course.stuno == stu_course.stuno).filter(Student_Course.course == stu_course.course).filter(Student_Course.seq == stu_course.seq).update(update_course)
        conn.commit()
    except Exception as e:
        raise e
    finally:
        conn.close()
    return update_course


def del_score(conn: Session, stuno: str, course: str, seq: int):
    if course is not None and seq is not None:
        conn.query(Student_Course).filter(Student_Course.stuno == stuno).filter(Student_Course.course == course).filter(Student_Course.seq == seq).delete()
        conn.commit()
        return "删除了一条记录成功"
    else:
        conn.query(Student_Course).filter(Student_Course.stuno == stuno).delete()
        conn.commit()
        return "删除一个学生的成绩记录成功"
