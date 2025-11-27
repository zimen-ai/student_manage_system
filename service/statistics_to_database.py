from sqlalchemy.orm import Session
from sqlalchemy import Select, text
from student_app.moudle_database_orm.student_database import Student, Student_Course, Student_Job
import logging
from student_app.service.table_service import Table


'''
- 查询所有超过30岁的学员的信息
'''
def get_gt_age(conn: Session, age: int):
    result = conn.query(Student).filter(Student.age > age).all()
    list1 = [row for row in result]
    Table(list1)
    return list1
'''
- 统计每个班级男生女生的人数
'''
def get_boys_girls(conn: Session):
    with conn.begin():
        sql = text("""
        select classno, sex, sum(count(*)) over(partition by sex)
        from student
        group by classno,sex
        order by classno,sex
        """)
        result = conn.execute(sql)
    list1 = [row._asdict() for row in result]
    return list1


'''
- 查询每次考试成绩都在80分以上的学生的编号，姓名和成绩
'''
def get_gt_score(conn: Session, score: int):
    with conn.begin():
        sql = text("""
        select s.stuno, s.sname, min(sc.score) 最小成绩
        from student_course sc join student s on sc.stuno = s.stuno
        where score >= :score
        group by s.stuno
        """)
        result = conn.execute(sql, {"score": score})
    list1 = [row._asdict() for row in result]
    return list1

'''
- 查询有两次以上不及格的学生的姓名，班级和不及格成绩
'''
def get_fail_score(conn: Session):
    with conn.begin():
        sql = text("""
        select sc.stuno, s.sname, sc.course, sc.seq, sc.score, fail.不及格次数
        from (select stuno, sum(count(*)) over (partition by stuno) 不及格次数
        from student_course
        where score < 60
        group by stuno ) fail join student_course sc on sc.stuno =  fail.stuno
        join student s on sc.stuno = s.stuno
        where fail.不及格次数 >= 2 and sc.score < 60
        order by sc.score
        """)
        result = conn.execute(sql)
    list1 = [row._asdict() for row in result]

    return list1
'''
- 统计每次考试每个班级的平均分，按照从高到低排序
'''
def get_avg_score(conn: Session):
    with conn.begin():
        sql = text("""
        select s.classno, avg(score) 平均分
        from student_course sc join student s on sc.stuno = s.stuno
        group by s.classno
        order by 平均分
        """)
        result = conn.execute(sql)
    list1 = [row._asdict() for row in result]
    return list1

'''
- 统计就业薪资最高的前五名学生的姓名，班级和就业时间，就业公司
'''
def get_highest_salary(conn: Session, num: int):
    with conn.begin():
        sql = text("""
        select s.sname, s.classno, job.offer_date, job.company
        from student_job job join student s on job.stuno = s.stuno
        order by salary
        limit :num
        """)
        result = conn.execute(sql, {"num": num})
    list1 = [row._asdict() for row in result]
    return list1

'''
- 统计每个学生的就业时长（offer下发时间-就业开放时间）
'''
def get_offer_time(conn: Session):
    with conn.begin():
        sql = text("""
        select stuno, DATEDIFF(offer_date, cv_post_date) 就业时间
        from student_job
        """)
        result = conn.execute(sql)
    list1 = [row._asdict() for row in result]
    return list1


'''
- 统计每个班级的平均就业时长（只统计进入就业阶段的学生，也就是有就业开放时间）
'''
def calculate_job_time(conn:Session):
    try:
        with conn.begin():
            sql = text("""
            select classno, avg(DATEDIFF(offer_date, cv_post_date)) over(
            partition by classno
            ) avg_job_time
            from student_job job join student stu on job.stuno = stu.stuno
            where cv_post_date is not null 
            order by classno;
            """)
            result = conn.execute(sql)
        list1 = [row._asdict() for row in result]
        return list1
    except Exception as e:
        raise e
    finally:
        conn.close()


'''
成绩排名服务
'''
def calculate_rank(conn:Session, course: str, seq: int):
    try:
        with conn.begin():
            clear_result = conn.query(Student_Course).filter(Student_Course.course == course).update({"score_order": None})

            conn.query(Student_Course).filter(Student_Course.course == course
            ).update({"score_order": None})
            print(f"{course},{clear_result}条排名记录已经删除")
            sql = text("""
            with ranked as(
            Select courseno, score, rank() over (partition by course order by score desc) as rnk
            from student_course
            where course = :course and seq= :seq
            and score is not null)
            update student_course sc join ranked r on sc.courseno = r.courseno
            set sc.score_order = r.rnk
            where sc.course = :course and sc.seq= :seq
            """)
            result = conn.execute(sql, {"course": course, "seq": seq})
            flag = conn.query(Student_Course).filter(Student_Course.course == course).filter(Student_Course.seq == seq)
            print(f"{course}第{seq}次考试,共有{result.rowcount}行排名更新")
        print(f"{course}第{seq}次考试成绩录入完成")
        list1 = [row for row in flag]
        Table(list1)
        return list1
    except Exception as e:
        logging.error("依赖项异常", exc_info=True)
        raise e
    finally:
        conn.close()

