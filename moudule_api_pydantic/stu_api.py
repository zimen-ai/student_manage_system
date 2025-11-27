from enum import Enum
from pydantic import BaseModel, Field, ConfigDict
from datetime import date
from typing import Optional, List

from sqlalchemy import UniqueConstraint


class Stu(BaseModel):
    stuno: str = Field(description="学号以2025作为前缀，例如2025001")
    classno: str
    sname: str = Field(max_length=50)
    hometown: str
    college: str
    major: str
    school_date: date
    graduate_date: date
    degree: str
    advisor_id: str
    age: int
    sex: str


class CourseName(str, Enum):
    Python = "python"
    Linux = "linux"
    MySQL = "mysql"
    FastAPI = "fastapi"


class Stu_course(BaseModel):
    courseno: int
    course: Optional[List[CourseName]] = Field(
        None,
        description="选课信息栏校验(可已从以下课程中选一门或者多门)：python/linux/mysql/fastapi"
    )
    seq: int
    stuno: str
    score: int
    score_order: int

    model_config = ConfigDict(use_enum_values=True)



class Stu_job(BaseModel):
    jobno: int
    stuno: str
    cv_post_date: date
    offer_date: date
    company: str
    salary: int
