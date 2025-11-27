from sqlalchemy.orm import Session
from sqlalchemy import func, VARCHAR
from student_app.moudle_database_orm.student_database import Student, Student_Course, Student_Job
from student_app.moudule_api_pydantic.stu_api import Stu, Stu_course, Stu_job


def post_stu(conn: Session, stu: Stu):
    flag = conn.query(func.max(Student.stuno)).scalar()
    max_str = str(flag) if flag is not None else None
    next_num = 1
    if max_str and max_str.startswith('2025'):
        try:
            current = int(max_str[4:])
            next_num = current + 1
        except (ValueError, IndexError):
            pass
    new_stuno = f"2025{next_num:03d}"

    try:
        student = Student(
            stuno=new_stuno,
            classno=stu.classno,
            sname=stu.sname,
            hometown=stu.hometown,
            college=stu.college,
            major=stu.major,
            school_date=stu.school_date,
            graduate_date=stu.graduate_date,
            degree=stu.degree,
            advisor_id=stu.advisor_id,
            age=stu.age,
            sex=stu.sex
            )
        conn.add(student)
        conn.commit()
        conn.refresh(student)
    except Exception as e:
        raise e
    finally:
        conn.close()
    return student


def get_stuno(conn: Session, stuno: str, sname: str, classno: str):
    if stuno is None and sname is None and classno is None:
        result =  conn.query(Student).all()
        list1 = [row for row in result]
        return list1
    elif stuno is not None:
        result = conn.query(Student).filter(Student.stuno == stuno).all()
        list1 = [row for row in result]
        return list1
    elif sname is not None:
        sname = sname.strip()
        result = conn.query(Student).filter(Student.sname == sname).all()
        list1 = [row for row in result]
        return list1
    elif classno is not None:
        classno = classno.strip()
        result = conn.query(Student).filter(Student.classno == classno)
        list1 = [row for row in result]
        return list1
    else:
        return {"message": "输入有误，请重新输入"}



def put_stu(conn: Session, stuno: str, sname: str, classno: str, hometown: str, college: str, major: str, school_date: str, graduate_date: str, degree: str, advisor_id : str, age: int, sex: str):
    if sname is not None:
        flag = conn.query(Student).filter(Student.stuno == stuno).update({'sname': sname})
        return flag
    elif classno is not None:
        flag = conn.query(Student).filter(Student.stuno == stuno).update({'classno': classno})
        return flag
    elif hometown is not None:
        flag = conn.query(Student).filter(Student.stuno == stuno).update({'hometown': hometown})
        return flag
    elif college is not None:
        flag = conn.query(Student).filter(Student.stuno == stuno).update({'college': college})
        return
    elif major is not None:
        flag = conn.query(Student).filter(Student.stuno == stuno).update({'major': major})
        return
    elif school_date is not None:
        flag = conn.query(Student).filter(Student.stuno == stuno).update({'school_date': school_date})
        return flag
    elif graduate_date is not None:
        flag = conn.query(Student).filter(Student.stuno == stuno).update({'graduate_date': graduate_date})
        return flag
    elif degree is not None:
        flag = conn.query(Student).filter(Student.stuno == stuno).update({'degree': degree})
        return flag
    elif advisor_id is not None:
        flag = conn.query(Student).filter(Student.stuno == stuno).update({'advisor_id': advisor_id})
        return flag
    elif age is not None:
        flag = conn.query(Student).filter(Student.stuno == stuno).update({'age': age})
        return flag
    elif sex is not None:
        flag = conn.query(Student).filter(Student.stuno == stuno).update({'sex': sex})
        return flag
    else:
        flag = conn.query(Student).filter(Student.stuno == stuno).update(sname, classno, hometown, college, major, school_date,graduate_date,degree,advisor_id,age,sex)
        return flag
