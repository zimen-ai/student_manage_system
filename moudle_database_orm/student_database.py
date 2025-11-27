from student_app.config.database_link import Base
from sqlalchemy import Column, Integer, String, ForeignKey, Date, UniqueConstraint
'''

'''
class Student(Base):
    __tablename__ = 'student'
    stuno = Column(String(7), primary_key=True, comment="学生编号")
    classno = Column(String(50), nullable=True, comment="学生班级")
    sname = Column(String(50), nullable=False, comment="学生姓名")
    hometown = Column(String(50), nullable=True, comment="籍贯")
    college = Column(String(50), nullable=True, comment="毕业院校")
    major = Column(String(50), nullable=True, comment="专业")
    school_date = Column(Date, nullable=True, comment="入学时间")
    graduate_date = Column(Date, nullable=True, comment="毕业时间")
    degree = Column(String(50), nullable=True, comment="学历")
    advisor_id = Column(String(50), nullable=True, comment="顾问编号")
    age = Column(Integer, nullable=True, comment="年龄")
    sex = Column(String(50), nullable=True, comment="性别")


class Student_Course(Base):
    __tablename__ = 'student_course'
    courseno = Column(Integer, primary_key=True, autoincrement=True, comment="选课信息编号")
    course= Column(String(50), nullable=True, comment="科目信息")
    seq = Column(Integer, nullable=True, comment="考核次序")
    stuno = Column(String, ForeignKey("student.stuno"), index=True)
    score = Column(Integer, nullable=True, comment="成绩")
    score_order = Column(Integer, nullable=True, comment="考核名次")
    '''
    每人每次考试只能有一个成绩
    '''
    # __table_args__ = (
    #     UniqueConstraint('stuno', 'course', 'seq', name='uniq_stuno_course_seq'),
    # )

class Student_Job(Base):
    __tablename__ = 'student_job'
    jobno = Column(Integer, primary_key=True, autoincrement=True, comment="就业信息编号")
    stuno = Column(String, ForeignKey("student.stuno"), index=True)
    cv_post_date = Column(Date, nullable=True, comment="简历开放时间")
    offer_date = Column(Date, nullable=True, comment="offer下发时间")
    company = Column(String(50), nullable=True, comment="就业公司名称")
    salary = Column(Integer, nullable=True, comment="就业薪资")



